#!/usr/bin/env python3

"""


Notes:
- Solving should actively show the number changes as the algorithm works.
    - Enable/Disable
    - Speed control
    
TODO:
 - Draw peer indexes on the edge of the grid in the format of norvig.com
   incorporate with settings.
   
IDEAS:
- Save state?
- Settings > Proven Candidates: Shows all candidates that are proven by visible
  grid.
- Settings > 3D Medusa: highlight all 3D Medusa pairs in colors/ways.
  - Faint line in backdrop connecting the two.

BUGS:
- Sporadically when selecting candidates, the displayed candidate will be a 
  block off by 1. It seems to always be the right or bottom-right of selected.
  Corresponds with the cursor and displays the selected candidate on the grid, 
  under the popup. Due to the padding of the popup() event area. Repeatable if 
  click event happens on the outer 3px(?) border of the cell.
"""

import tkinter as tk
from PIL import Image, ImageTk
import math
import random

debug = False
if debug:
    import random
    import time


class Sudoku():
    """AI generated, simply plugged in."""
    def __init__(self, grid):
        self.grid = grid
    
    def is_valid(self, board, row, col, num):
        # Check row and column
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        
        # Check 3x3 subgrid
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[start_row + i][start_col + j] == num:
                    return False
        return True
    
    def generate(self, clues=35):
        # 1. Create a full valid board
        #self.grid = [[0] * 9 for _ in range(9)]
        self.fill_board(self.grid)
        solution = [row[:] for row in self.grid]
        
        # 2. Create a randomized list of all 81 cell coordinates
        cells = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(cells)
        
        # 3. Remove numbers while maintaining a unique solution
        cells_to_remove = 81 - max(17, min(81, clues)) # 17 is the mathematical minimum
        removed = 0
        
        for r, c in cells:
            if removed >= cells_to_remove:
                break
            backup = self.grid[r][c]
            self.grid[r][c] = 0
            
            # Ensure only 1 solution exists
            board_copy = [row[:] for row in self.grid]
            if self.count_solutions(board_copy) != 1:
                self.grid[r][c] = backup
            else:
                removed += 1
                
        return solution
        
    def solve(self):
        for row in range(9):
            for col in range(9):
                if self.grid[row][col] == 0:
                    for num in range(1, 10):
                        if self.is_valid(self.grid, row, col, num):
                            self.grid[row][col] = num

                            if self.solve():
                                return True

                            # Backtrack if the current path fails
                            self.grid[row][col] = 0

                    return False
        return True
        
    def fill_board(self, board):
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    nums = list(range(1, 10))
                    random.shuffle(nums)
                    for num in nums:
                        if self.is_valid(board, row, col, num):
                            board[row][col] = num
                            if self.fill_board(board):
                                return True
                            board[row][col] = 0
                    return False
        return True
        
    def count_solutions(self, board, limit=2):
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    count = 0
                    for num in range(1, 10):
                        if self.is_valid(board, row, col, num):
                            board[row][col] = num
                            count += self.count_solutions(board, limit)
                            board[row][col] = 0
                            if count >= limit:
                                return count
                    return count
        return 1
      
    def valid_peer(self, grid_, x, y):
        """Strictly verify that the peer at xy coordinates is valid in row, 
        column, and unit."""
        # Check row
        for x_ in range(len(grid_[y])):
            if grid_[y][x_] == grid_[y][x] and x_ != x:
                if debug: print(f"valid_peer(): Check row failed")
                return False
        
        # Check column
        for y_ in range(len(grid_)):
            if grid_[y_][x] == grid_[y][x] and y_ != y:
                if debug: print(f"valid_peer(): Check column failed")
                return False

        # Check unit
        xo = 0
        yo = 0
        
        if x in [1, 4, 7]:
            xo += 1
        elif x in [2, 5, 8]:
            xo += 2
            
        if y in [1, 4, 7]:
            yo += 1
        elif y in [2, 5, 8]:
            yo += 2
            
        for uy in range(y-yo, (y-yo)+3):
            for ux in range(x-xo, (x-xo)+3):
                if y == uy and x == ux:
                    continue
                
                if grid_[y][x]  == grid_[uy][ux]:
                    if debug: print("valid_row(): Check unit failed")
                    return False
                
        return True
    
    def valid_row(self, grid, row, y):
        """Check that all peers in the provided row are valid (No duplicates) 
        against row, column, and unit peers, considering row is different from 
        grid.
        
            - grid - Vanilla grid 
            - row  - list of row values to be checked
            - y    - the y coordinate of row being checked"""
        grid_ = grid
        grid_[y] = row
        
        for x in range(len(row)):
            if not valid_peer(grid_, x, y):
                return False

        return True
    
    def clear_grid(self):
        for y in range(9):
            for x in range(9):
                self.grid[y][x] = 0
                
        return True
    
class GridSelect():
    """
    TODO:
    - Incorporate window dimensions from the parent. EG. Class argument
    - pass self.candidates to class for highlighting the populated candidates
      and disabling selection.
    - Right click on selection to select multiple, though this should be disablable
    - Extra buttons at bottom of popup to allow for clearing all candidates, 
      this should be a boolean at popup() call.
    # BUGS

    """
    def __init__(self, grid):
        #super().__init__(grid)
        self.grid = grid
        
        self.width = 50
        self.height = 65
               
        self.y_offset = 15
        
        self.selection = None
        self.cand_slct_bg = tk.PhotoImage(file="img/cand-select.gif")
        
        self.x = 0
        self.y = 0

        self.callback = None
        self.trash_callback = None
        
        # Prevent ghost popups
        self.wid = None

    def popup(self, e=None, callback=None, trash_callback=None):
        """
        Callback:
            - Calls with e.x, e.y, and selected number as arguments
        """
        self.e = e
        
        self.x = math.floor(e.x / self.width)
        self.y = math.floor(e.y / (self.height - self.y_offset))
        
        # Only allow one popup at a time
        if self.wid != None:
            self.popup_destroy()
            
        self.selection = None
        
        self.pu = tk.Canvas(self.grid, \
                            height=self.height, \
                            width=self.width, \
                            bg="grey",\
                            bd=0, highlightthickness=0)
                            
        self.pu.bind("<Button-1>", self.click_event)
        self.pu.bind("<Motion>", self.highlight_block)
        self.pu.bind("<Escape>", self.popup_destroy)
        # BUG: Decide a better way of doing this. The popup window behaves 
        #   better when persistant. However, with right/left click bound, 
        #   what is the answer for an intuitive <Esc> without choosing a 
        #   selection?
        #   - Click again in the same unit?
        #   - Exit button, <Esc> bind, and maybe a <Double-Button>?
        #self.pu.bind("<Leave>", self.popup_destroy)
        
        # y+15 for accessories, +23 to comfortably offset center
        x = e.x + 23
        y = e.y + 15
        
        # Prevent East-South side fall off canvas
        # BUG: This is believed to be causing the selection to draw the wrong
        #   unit on click event. If clicked on the edge of a unit, the coords
        #   end up on the cell under the cursor.
        root_w = self.grid.winfo_width()
        root_h = self.grid.winfo_height()
        if (e.x + self.width) > root_w:
            x = e.x - (self.width / 2) + 4
        
        if (e.y + self.height) > root_h:
            y = e.y - (self.height / 2) + 4
        
        self.wid = self.grid.create_window(x, y, window=self.pu)
        self.pu_img = self.pu.create_image(25, 32,
                                           image=self.cand_slct_bg)

        if callback != None:
            # DEBUG
            if debug: print("GridSelect::popup(): callback != None - 3OG")
            self.callback = callback
        
        if trash_callback != None:
            if debug: print("GridSelect::popup(): trash_callback != None - 3OH")
            self.trash_callback = trash_callback

    def click_event(self, e):
        nums = [[1,2,3],[4,5,6],[7,8,9]]
        #x = math.floor(e.x / 31)
        #y = math.floor(e.y / 31)
                
        #print(f"GridSelect::click_event(): x{x}y{y} r{nums[y][x]}")
        x,y = 0,0

        if e.y < 15:
            # Delete button
            if e.x < 24:
                if self.e.num == 1:
                    self.trash_callback(self.x, self.y, "peer")
                    self.popup_destroy()
                elif self.e.num == 3:
                    self.trash_callback(self.x, self.y, "cand")
                    self.popup_destroy()

            # Close button
            else:
                self.popup_destroy()
                return
            
        else:
            if e.x < 16:
                x = 0
            elif e.x > 17 and e.x < 33:
                x = 1
            elif e.x > 34:
                x = 2
            else:
                return
                
            if e.y > 16 and e.y < 31:
                y = 0
            elif e.y > 32 and e.y < 48:
                y = 1
            elif e.y > 49:
                y = 2
            else:
                return


        self.selection = nums[y][x]
        self.popup_destroy()

        if self.callback != None:
            # DEBUG
            if debug:
                print("GridSelect::click_event(): callback != None")
                print(f"CuPop:click_event(): x{x}y{y} e.x{e.x}e.y{e.y}")
            self.callback(self.e.x, self.e.y, nums[y][x])
            
        return True
        
    def highlight_block(self, e):
        """Highlight the active cell the cursor is currently over."""
        self.pu.delete("highlight")
        
        if debug: print(f"hglght_block(): x{e.x} y{e.y}")
        
        if e.y < 15:
            if e.x < 24:
                x = (0, 24)
                y = (0, 14)
            else:
                x = (25, 50)
                y = (0, 14)
            
        else:
            if e.x < 16:
                x = (0, 16)
            elif e.x > 17 and e.x < 33:
                x = (17, 33)
            elif e.x > 34:
                x = (33, 50)
            else:
                x = (0, 0)
                y = (0, 0)
                
            if e.y > 16 and e.y < 31:
                y = (15, 31)
            elif e.y > 32 and e.y < 48:
                y = (32, 48)
            elif e.y > 49:
                y = (49, 65)
            else:
                x = (0, 0)
                y = (0, 0)
            
        for i in range(y[1] - y[0]):
            self.pu.create_line(x[0], y[0]+i, x[1], y[0]+i, 
                                fill="red", tags="highlight")
        self.pu.tag_raise(self.pu_img)
   
    def xy2grid(self):
        None
   
    def popup_destroy(self, e=None):
        """Destroy popup"""
        self.pu.delete(self.pu_img)
        self.pu.destroy()
        self.wid = None

class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.resizable(width=False, height=False)
        
        # +6 for unit seperation
        self.grid_width = 456 + 6
        self.grid_height = 456 + 6
        
        if debug: self.root.geometry("466x466+1998+350")
        
        self.block_x = 50
        self.block_y = 50
        
        # Copy vanilla list for reset
        self.vanilla_grid = [[0] * 9 for _ in range(9)]
        self.vanilla_lock = [[False] * 9 for _ in range(9)]
        
        self.grid = self.vanilla_grid[:]
        self.grid_lock = self.vanilla_grid[:]
        self.update_loop = False
        
        self.sudoku = Sudoku(self.grid)
        
        # Populate a 3 dimensional list containing peer candidates[y][x][c]
        self.candidates = [[[None for _ in range(9)]
                                  for _ in range(9)]
                                  for _ in range(9)]
                                  
        self.peers = [[[None for _ in range(9)]
                             for _ in range(9)]
                             for _ in range(9)]
        
        self.cand_img = [None for i in range(9)]
        self.cand_img[0] = tk.PhotoImage(file="img/cand-1.gif")
        self.cand_img[1] = tk.PhotoImage(file="img/cand-2.gif")
        self.cand_img[2] = tk.PhotoImage(file="img/cand-3.gif")
        self.cand_img[3] = tk.PhotoImage(file="img/cand-4.gif")
        self.cand_img[4] = tk.PhotoImage(file="img/cand-5.gif")
        self.cand_img[5] = tk.PhotoImage(file="img/cand-6.gif")
        self.cand_img[6] = tk.PhotoImage(file="img/cand-7.gif")
        self.cand_img[7] = tk.PhotoImage(file="img/cand-8.gif")
        self.cand_img[8] = tk.PhotoImage(file="img/cand-9.gif")
        
        self.peer_img = [None for i in range(9)]
        self.peer_img[0] = tk.PhotoImage(file="img/peer-1.gif")
        self.peer_img[1] = tk.PhotoImage(file="img/peer-2.gif")
        self.peer_img[2] = tk.PhotoImage(file="img/peer-3.gif")
        self.peer_img[3] = tk.PhotoImage(file="img/peer-4.gif")
        self.peer_img[4] = tk.PhotoImage(file="img/peer-5.gif")
        self.peer_img[5] = tk.PhotoImage(file="img/peer-6.gif")
        self.peer_img[6] = tk.PhotoImage(file="img/peer-7.gif")
        self.peer_img[7] = tk.PhotoImage(file="img/peer-8.gif")
        self.peer_img[8] = tk.PhotoImage(file="img/peer-9.gif")

        self.notify_close = tk.PhotoImage(file="img/notify-close.gif")

        # GUI Method
        self.__gui__()
    
    # GUI Methods
    def __gui__(self):
        self.menubar = tk.Menu(self.root)
        
        # Difficulty
        self.difficulty = tk.Menu(self.menubar, tearoff=0)
        self.difficulty.add_command(label="Easy", command=None)
        self.difficulty.add_command(label="Medium", command=None)
        self.difficulty.add_command(label="Hard", command=None)
        
        # File
        self.file = tk.Menu(self.menubar, tearoff=0)
        self.file.add_command(label="New", command=self.generate)
        self.file.add_command(label="Verify", command=self.verify)
        self.file.add_separator()
        self.file.add_command(label="Solve", command=self.solve)
        #self.file.add_command(label="Forge", command=self.forge)
        self.file.add_separator()
        self.file.add_command(label="Input String", command=self.input_string)
        self.file.add_command(label="Output String", command=self.output_string)
        self.file.add_separator()
        self.file.add_command(label="Exit", command=self.root.destroy)
        self.menubar.add_cascade(label="File", menu=self.file)
        
        # Daily
        if debug:
            self.daily = tk.Menu(self.menubar, tearoff=0)
            self.daily.add_command(label="New York Times", command=None)
            self.daily.add_command(label="USA Today", command=None)
            self.daily.add_command(label="Washington Post", command=None)
            self.daily.add_command(label="AARP", command=None)
            self.daily.add_command(label="Sudoku.com", command=None)
            self.daily.add_command(label="sudokuwiki.org", command=None)
            self.daily.add_command(label="dailysudoku.com", command=None)
            self.daily.add_command(label="daily-sudoku.com", command=None)
            self.menubar.add_cascade(label="Daily", menu=self.daily)

        # Settings
        if debug:
            self.settings = tk.Menu(self.menubar, tearoff=0)
            
            self.settings.add_command(label="Sticky Popup", command=None)

            #self.lpsp = self.settings.add_command(label="Loop Speed", command=None)
            self.ls = tk.Menu(self.settings, tearoff=0)
            self.ls.add_command(label="1x", command=None)
            self.ls.add_command(label="2x", command=None)
            self.ls.add_command(label="5x", command=None)
            self.settings.add_cascade(label="Reduce Speed", menu=self.ls)
            
            self.settings.add_command(label="Solve Loop", command=None)
            self.settings.add_command(label="Input String", command=None)
            self.settings.add_command(label="Theme", command=None)
            self.menubar.add_cascade(label="Settings", menu=self.settings)
        
        # About Me
        self.about = tk.Menu(self.menubar, tearoff=0)
        self.about.add_command(label="About Sudoku", command=self.about_sudoku)
        self.about.add_separator()
        self.about.add_command(label="About Me", command=self.about_me)
        self.menubar.add_cascade(label="About", menu=self.about)
        
        # Debug
        if debug:
            self.debug = tk.Menu(self.menubar, tearoff=0)
            self.debug.add_command(label="debug_()", command=self.debug_)
            self.debug.add_command(label="update_grid()", 
                command=self.update_grid)
            self.debug.add_command(label="cycle_grid()",
                command=lambda : self.cycle_grid(True))
            self.debug.add_command(label="cheat_grid()", 
                command=self.cheat_grid)
            self.debug.add_separator()
            self.debug.add_command(label="Clear Grid",
                command=self.clear_grid)
            self.debug.add_command(label="Show Cands",
                command=lambda : self.show_cand(all=True))
            self.debug.add_command(label="Hide Cands",
                command=lambda : self.hide_cand(all=True))
            self.debug.add_command(label="Show Peers",
                command=self.show_peers_dbg)
            self.debug.add_command(label="Hide Peers",
                command=lambda : self.hide_peer(all=True))
            self.debug.add_separator()
            self.debug.add_command(label="neo()",
                command=self.neo)
            self.debug.add_command(label="operator()",
                command=self.operator)
            self.menubar.add_cascade(label="Debug", menu=self.debug)
            
        self.root.config(menu=self.menubar)
     
        ### Draw grid and supporting images
        self.__draw_grid__()
        self.__draw_candidates__()
        self.__draw_peers__()
        
        ### Events
        self.__events__()
        
    def __draw_grid__(self):
        ### Draw grid border
        self.grid_bd = tk.Canvas(self.root, width=self.grid_width + 4,
                                 height=self.grid_height + 4,
                                 bd=0, highlightthickness=0)
        self.grid_bd.pack()
        
        # North and West grey border lines
        self.grid_bd.create_line(0, 0, self.grid_width + 4, 0, fill="#a0a0a0")
        self.grid_bd.create_line(0, 1, self.grid_width + 4, 1, fill="#a0a0a0")
        self.grid_bd.create_line(0, 0, 0, self.grid_height + 4, fill="#a0a0a0")
        self.grid_bd.create_line(1, 0, 1, self.grid_height + 4, fill="#a0a0a0")
        
        # East and South white border lines
        self.grid_bd.create_line(self.grid_width + 2, 2,
                                 self.grid_width + 2, self.grid_height + 3,
                                 fill="#a0a0a0")
        self.grid_bd.create_line(self.grid_width + 3, 2,
                                 self.grid_width + 3, self.grid_height + 4,
                                 fill="#a0a0a0")
        self.grid_bd.create_line(2, self.grid_height + 2,
                                 self.grid_width + 2, self.grid_height + 2,
                                 fill="#a0a0a0")
        self.grid_bd.create_line(2, self.grid_height + 3,
                                 self.grid_width + 3, self.grid_height + 3,
                                 fill="#a0a0a0")
        
        ### Draw grid
        self.grid_gui = tk.Canvas(self.grid_bd, width=self.grid_width,
                              height=self.grid_height,
                              bd=0, highlightthickness=0)
        self.grid_bd.create_window(2, 2, anchor="nw", window=self.grid_gui)
        self.c_pu = GridSelect(self.grid_gui)
        
        x = 0
        y = 0
        m = x
        
        for i in range(1, 9):
            m += self.block_x
            
            # Peer dividors
            self.grid_gui.create_line(m, y, m, self.grid_height)
            self.grid_gui.create_line(x, m, self.grid_width, m)

            # 3px unit dividors
            if i == 3 or i == 6:
                self.grid_gui.create_line(m + 1, y, m + 1, self.grid_height)
                self.grid_gui.create_line(m + 2, y, m + 2 , self.grid_height)
                self.grid_gui.create_line(x, m + 1, self.grid_width, m + 1)
                self.grid_gui.create_line(x, m + 2, self.grid_width, m + 2)
                
                m += 2
            
            m += 1

    def __draw_candidates__(self):
        """
        - 10x12 candidate blocks
        - x: 5px margin, 5px padding
        - y: 1 px margin, 3px padding
        """
        # canvas constants
        x = 5
        y = 4

        # index steps
        xi = 0
        yi = 0
        
        # position floats
        xx = x
        yy = y
        
        # Loop grid y
        for gy in range(1, 10):
            xp = 0
            xi = 0
            
            # Loop grid x
            for gx in range(1, 10):
                # Candidate step
                step = 0
                
                # Loop xy in unit and draw candidate image
                for _ in range(3): 
                    for _ in range(3):
                        # xx + img offset + x padding(3px separator)
                        self.candidates[yi][xi][step] = self.grid_gui.create_image(
                                                       xx + (10 / 2) + xp,
                                                       yy + (12 / 2),
                                                       image=self.cand_img[step],
                                                       state="hidden",
                                                       tags="candidates")
                        step += 1
                        # 1/2 img width + 5px padding for spacing
                        xx += 15
                    
                    # Reset x, increment y in unit
                    xx = 51 * (gx - 1) + x
                    yy += 15
                
                # self.candidates index increment
                xi += 1 if gx < 10 else 0
                
                # Increment x, reset y on grid
                xx = 51 * gx + x
                yy = 51 * (gy - 1) + y
            
                # 3px unit separator
                if gx == 3 or gx == 6:
                    xp += 2
            
            # self.candidate index increment
            yi += 1 if gy < 10 else 0
            
            # 3px unit separator        
            if gy == 3 or gy == 6:
                y += 2
            
            # Reset x, increment y on grid
            xx = x
            yy = 51 * gy + y
    
    def __draw_peers__(self):
        # TODO: Move the peers up 1-2px on last row of unit
        xp = 11
        # Uneven 4px top, 3 px bottom
        yp = 4

        xx = xp
        yy = yp
        
        w = 28
        h = 41
        
        for y in range(9):
            if y == 2 or y == 5:
                yy += 2
            
            for x in range(9):
                if x == 2 or x == 5:
                    xx += 2
                
                for n in range(9):
                    self.peers[y][x][n] = self.grid_gui.create_image( \
                                               xx + (w / 2), \
                                                yy + (h / 2), \
                                               image=self.peer_img[n], \
                                               state="hidden", \
                                               tags="peers")
                
                xx += w + (xp * 2) + 1
            
            xx = xp
            yy += h + 9 + 1
    
    def __events__(self):
        # TODO: Clearly document the callback path of these methods.
        #       Arguments are defined in GridSelect::left_click()
        self.grid_gui.bind("<Button-1>", 
            lambda e : self.btn_1_event(e))
        self.grid_gui.bind("<Button-3>", 
            lambda e : self.btn_3_event(e))
        self.root.bind("<KeyPress-n>", 
            lambda e : self.generate(e))

    def btn_1_event(self, e):
        xy = self.xy2grid(e.x, e.y)
        if self.grid_lock[xy[1]][xy[0]]:
            return
        
        self.c_pu.popup(e, self.toggle_peer, self.clear_unit)
        
    def btn_3_event(self, e):
        xy = self.xy2grid(e.x, e.y)
        if self.grid_lock[xy[1]][xy[0]]:
            return
            
        self.c_pu.popup(e, self.toggle_cand, self.clear_unit)

    # GUI Support Methods
    def input_string(self):
        ips = tk.Toplevel(self.root)

        g_str = "450x25"
        x = self.root.winfo_x()
        y = self.root.winfo_y()
        ips.geometry(f"{g_str}+{x + 10}+{y + 60}")

        input = tk.Entry(ips, width=67)
        input.grid(row=0, column=0)
        input.focus()
        
        ok = tk.Button(ips, text="Ok", width=5, height=1, 
                       command=lambda : self.draw_string(input.get()))
        ok.grid(row=0, column=1)
        
    def output_string(self):
        g_str = ""
        
        for y in range(9):
            for x in range(9):
                g_str += str(self.grid[y][x])
                
        self.root.clipboard_clear()
        self.root.clipboard_append(g_str)
        
        return True
        
    def draw_string(self, string):
        """ Take an input string and populate the grid.
        308967001040352080020000070070000090000873000500010003004705100905400207830621004
        
        TODO: validate input and accept 0's, periods, etc.
        """
        self.clear_grid()
        step = 0
        if debug: print(f"grid:{self.grid}")
        for y in range(9):
            for x in range(9):
                self.grid[y][x] = int(string[step:step+1])
                step += 1
   
                if self.grid[y][x] != 0:
                    self.show_peer(x, y, self.grid[y][x])
                    
        if debug: print(f"grid: {self.grid}")   
    
    def update_grid(self):
        """
         - draw - 
         - loop - 
        """
        self.clear_grid()
        
        for y in range(len(self.grid)):
            for x in range(len(self.grid)):
                if self.grid[y][x] != 0:
                    self.show_peer(x, y)
                    
    def clear_grid(self):     
        self.update_loop = False
        self.hide_cand(all=True)
        self.hide_peer(all=True)

    def clear_unit(self, x, y, type=None):
        """Clear the unit of described type."""
        if type == "cand":
            for i in range(9):
                self.hide_cand(x, y, cell=True)
            return True
        
        elif type == "peer":
            self.hide_peer(x, y, cell=True)
            return True

        for i in range(9):
            self.hide_cand(x, y, cell=True)
        self.hide_peer(x, y, cell=True)
        return True
        
    def toggle_cand(self, x, y, n=None):
        xy = self.xy2grid(x, y)
        state = self.grid_gui.itemcget(self.candidates[xy[1]][xy[0]][n-1], \
                                        "state")
        
        if state == "normal":
            state = "hidden"
        elif state == "hidden":
            state = "normal"
        else:
            state = "hidden"
            
        self.grid_gui.itemconfig(self.candidates[xy[1]][xy[0]][n-1], 
                                state=state)
                                
    def toggle_peer(self, x, y, n=None):
        xy = self.xy2grid(x, y)
        x = xy[0]
        y = xy[1]
        
        state = self.grid_gui.itemcget(self.peers[xy[1]][xy[0]][n-1], \
                                "state")
        
        self.grid_gui.itemconfig(self.peers[y][x][self.grid[y][x] - 1],
                                 state="hidden")        

        if state == "normal":
            self.grid[y][x] = 0
            state = "hidden"
            
        elif state == "hidden":
            self.grid[y][x] = n
            state = "normal"

        self.grid_gui.itemconfig(self.peers[y][x][n-1], 
                                state=state) 
                                
    def show_cand(self, x=None, y=None, n=None, all=False):
        """ BUG: """
        if all:
            self.grid_gui.itemconfig("candidates", state="normal")
                                             
        else:
            if debug:
                print(f"GUI::show_cand(): x{x} y{y} num{n}") # DEBUG
            
            xy = self.xy2grid(x, y)
            self.grid_gui.itemconfig(self.candidates[xy[1]][xy[0]][n-1], 
                                     state="normal")
        
    def hide_cand(self, x=None, y=None, n=None, cell=False, all=False):
        """Hide candidates"""
        #TODO: define clearly x, y with explicit arguments, not None
        if all:
            self.grid_gui.itemconfig("candidates", state="hidden")
        
        elif cell:
            for i in self.candidates[y][x]:
                self.grid_gui.itemconfig(i, state="hidden")
                
        else:
            xy = self.xy2grid(x, y)
            self.grid_gui.itemconfig(self.candidates[xy[1]][xy[0]][n-1], 
                                     state="hidden")

    def show_peer(self, x=None, y=None, n=None, disabled=False, all=False):
        if all:
            peer = "peers"
        else:
            if n == None and self.grid[y][x] != 0:
                peer = self.peers[y][x][self.grid[y][x] - 1]
            elif n != None:
                peer = self.peers[y][x][n-1]
            else:
                if debug: print("GUI:show_peer(): Possible unhandled exception")
                return False
            
        self.grid_gui.itemconfig(peer, state="normal")
        
        return True
        
    def hide_peer(self, x=None, y=None, n=None, cell=None, all=False):
        if all:
            self.grid_gui.itemconfig("peers", state="hidden")
        
        elif cell:
            for i in self.peers[y][x]:
                self.grid_gui.itemconfig(i, state="hidden")
                
        else:
            xy = self.xy2grid(x, y)
            self.grid_gui.itemconfig(self.peers[xy[1]][xy[0]][n-1], 
                                     state="hidden")

    def xy2grid(self, x, y):
        """Given xy, return the grid location of xy click coordinates.
            - Returns (x, y)"""
        xx = math.floor(x / self.block_x)
        yy = math.floor(y / self.block_y)
        
        if debug:
            print(f"GUI::xy2grid(): x{xx}y{yy}")
        
        return (xx, yy)
    
    def grid2xy(self, x, y):
        """ Given xy grid coordinate return the TKinter geometry coordinate."""
        xx = x * 51 
        yy = y * 51
        
        if x > 2 and x < 6:
            xx += 2
        elif x > 5:
            xx += 4
            
        if y > 2 and y < 6:
            yy += 2
        elif y > 5:
            yy += 4
            
        return (xx, yy)
    
    # Sudoku Methods
    def generate(self, e=None):
        self.reset_grid()
        self.sudoku.clear_grid()
        self.solution = self.sudoku.generate()
        
        for y in range(9):
            for x in range(9):
                if self.grid[y][x] != 0:
                    self.grid_lock[y][x] = True
        
        self.update_grid()
    
    def verify(self):
        """Verify the grid is solved or not and notify the UI."""
        for y in range(9):
            for x in range(9):
                r = self.sudoku.valid_peer(self.grid, x, y)
                
                if not r:
                    self.notify("Solved: False")
                    return False
                    
        self.notify("Solved: True")
        return True
        
    def solve(self):
        r = self.sudoku.solve()
        print(f"solve(): r: {r}")
        
        # True
        if r:
            self.notify("Solved: True")
        # False
        else:
            self.notify("Solved: False")
            
        self.update_grid()
   
    def forge(self):
        None
        
        return True
        
    def reset_grid(self):
        self.grid = self.vanilla_grid[:]
        self.grid_lock = self.vanilla_lock[:]
        if debug:
            print(f"GUI:reset_grid(): self.grid: {self.grid}")
            print(f"GUI:reset_grid(): self.grid_lock: {self.grid_lock}")
    
    # About Methods      
    def about_sudoku(self):
        blob = """Sudoku is a logic-based number puzzle played on a 9×9 grid divided into nine 3×3 boxes, where you fill in the digits 1 through 9 without repeating any digit in a row, column, or box. Even though it uses numbers, it requires zero math—just pure deduction. [1] (https://en.wikipedia.org/wiki/Sudoku), [2] (https://www.youtube.com/shorts/ScB9AcipGOg), [3] (https://www.britannica.com/topic/sudoku)

How It Works
Fill a 9×9 grid of 81 squares with the numbers 1 through 9 so every row, every column, and every 3×3 box contains each digit once with no repeats. No math is needed—it is purely a game of logic and elimination. [1] (https://www.youtube.com/watch?v=1Zzw51l74g0), [2] (https://www.youtube.com/watch?v=PUTKT8Hon1o), [3] (https://www.youtube.com/shorts/nOOha83uZIk), [4] (https://www.youtube.com/shorts/ScB9AcipGOg), [5] (https://www.youtube.com/watch?v=sxfDdYvY0Kg&t=63)

Core Rules

• Rows and columns: Each of the 9 horizontal rows and 9 vertical columns must hold the numbers 1–9 once.
• 3×3 boxes: The grid is split into nine 3×3 boxes marked by bold lines, and each box must also hold 1–9 once.
• Starting clues: Puzzles start with some numbers already filled in; more starting numbers usually mean an easier puzzle, and a standard Sudoku has one unique solution.
• No guessing: Use logic to rule out spots rather than guessing. [1] (https://www.youtube.com/watch?v=8zRXDsGydeQ), [2] (https://sudoku.com/how-to-play/sudoku-rules-for-complete-beginners/), [3] (https://www.nytimes.com/2023/03/02/crosswords/how-to-solve-sudoku.html), [4] (https://www.youtube.com/watch?v=xPk8ZH7iD_Y&t=15), [5] (https://www.youtube.com/watch?v=1Zzw51l74g0), [6] (https://www.youtube.com/shorts/ScB9AcipGOg)

Beginner Steps & Tips

• Look for nearly full lines or boxes: Check rows, columns, or 3×3 boxes missing just one or two numbers, then place what is left. [1] (https://www.youtube.com/watch?v=xPk8ZH7iD_Y&t=15), [2] (https://www.youtube.com/watch?v=PUTKT8Hon1o)
• Scan one number at a time: Pick a number (like 7) and scan rows and columns already holding a 7 to block out spots in nearby boxes. [1] (https://www.youtube.com/watch?v=Z95T8VPTlEY), [2] (https://www.youtube.com/watch?v=PUTKT8Hon1o)
• Jot down pencil marks: Write small candidate numbers in empty squares when a few digits might fit, then cross them out as you place more numbers. [1] (https://www.conceptispuzzles.com/index.aspx?uri=puzzle/sudoku/techniques), [2] (https://www.youtube.com/watch?v=8zRXDsGydeQ)
• Switch spots when stuck: Move to another box or number if you hit a wall, and check out Sudoku.com's beginner rules guide or The New York Times' beginner solving guide for extra walkthroughs. [1] (https://sudoku.com/how-to-play/sudoku-rules-for-complete-beginners/), [2] (https://www.nytimes.com/2023/03/02/crosswords/how-to-solve-sudoku.html), [3] (https://www.youtube.com/watch?v=PUTKT8Hon1o)
Watch these video walkthroughs to see how scanning and elimination work on a real grid:
Want to try a quick practice puzzle together, or learn pencil-mark tricks like naked pairs and Snyder notation?
"""

        self.about_sdku = tk.Toplevel(self.root)
        self.about_sdku.geometry(f"600x450+{self.grid_gui.winfo_rootx()}+{self.grid_gui.winfo_rooty()}")
        self.about_sdku.title("About Sudoku")
        
        t_box = tk.Text(self.about_sdku, height=28)
        t_box.insert("0.0", blob)
        t_box.config(state="disabled")
        t_box.pack()
        
    def about_me(self):
        about_x = 250
        about_y = 330
        
        about = tk.Toplevel(takefocus="true")
        about.bind("<Destroy>", self.operator)
        # Hide first spawn point
        about.withdraw()
        about.update()
        about.resizable("false", "false")
        about.attributes("-toolwindow", True)
        about.attributes("-topmost", True)

        ### Center the about me on parent window
        t = self.root.geometry().split("+")
        parent_x = int(t[0].split("x")[0])
        parent_y = int(t[0].split("x")[1])
        
        x_offset = int(t[1])
        y_offset = int(t[2])
        
        x_geom = x_offset + ((parent_x / 2) - (about_x / 2))
        y_geom = y_offset + ((parent_y / 2) - (about_y / 2))
        about.geometry(f"{about_x}x{about_y}+{math.floor(x_geom)}+{math.floor(y_geom)}")
        
        # Show About
        about.deiconify()
        
        # Naval Sailors Morse Image
        image = Image.open("newspaper-sudoku.jpg")
        # W x H
        image.thumbnail((200, 200))
        photo = ImageTk.PhotoImage(image)
        
        img = tk.Label(about, image=photo)
        img.image = photo
        img.pack()
        
        # Line Break
        lb2 = tk.Label(about)
        lb2.pack()
        
        # Version Information
        self.ver_lbl = tk.Label(about, text="Sudoku")
        self.ver_lbl.pack()
        
        desc_lbl = tk.Label(about, text="Simple... Sudoku.")
        desc_lbl.pack()
        
        subver_lbl = tk.Label(about, text="0.12.4")
        subver_lbl.pack()
        
        # Line Break
        lb3 = tk.Label(about)
        lb3.pack()
        
        # Author Information
        
        author_lbl = tk.Label(about, text="Tom Smith", justify="left")
        author_lbl.pack()
        author_lbl.bind("<Double-1>", self.neo)
        
        email_lbl = tk.Label(about, text="Thomas.Briggs.Smith@gmail.com", 
            justify="left")
        email_lbl.pack()
        
        github_link = tk.Label(about, 
            text="https://github.com/Tomm-Smith/Sudoku", justify="left", 
            foreground="blue", cursor="hand2")
        github_link.pack()
        github_link.bind("<Button-1>", 
            lambda x : webbrowser.open("https://github.com/Tomm-Smith/Sudoku"))
    
    # DEBUG
    def debug_(self):
        #print(self.root.geometry())
        #print(f"grid: {self.grid}")
        
        print("self.grid:")
        for y in range(9):
            for x in range(9):
               print(f"{x}{y}:{self.grid[y][x]} | ", end="")
            print()
     
        print("self.grid_lock")
        for y in range(9):
            for x in range(9):
                print(f"{x}{y} {self.grid_lock[y][x]} | ", end="")
            print()
            
        print("###---------------------------------------------------------------###")
    
    def notify(self, text):
        """Display a notification window in top left of grid."""
        notify = self.grid_gui.create_rectangle(5, 3, 300, 30, fill="grey")
        
        txt = self.grid_gui.create_text(88, 17, text=text, font=("Arial", 20))

        #close = self.grid_gui.create_image(290, 17, image=self.notify_close)
        
        def delete_notify():
            i = [notify, txt]
            for e in i:
                self.grid_gui.delete(e)
            
        self.root.after(5000, delete_notify) 

    def cycle_grid(self, e=None, run=True):
        """
        #BUG: When update() is running and the window is moved, it SOMETIMES
            moves back to the original position.
        TODO: Make this method exitable by user input.
        """
        self.root.bind("<Escape>", lambda e : self.cycle_grid(run=False))
        #self.root.bind("<Button-1>", lambda e : self.update_grid(run=False))
        #self.root.bind("<Button-3>", lambda e : self.update_grid(run=False))
        self.hide_cand(all=True)
        self.hide_peer(all=True)
        
        if not run:
            self.root.after_cancel(self.ugid)
            self.root.unbind("<Escape>")
            #self.__events__()
            return
        
        for y in range(9):
            for x in range(9):
                #print(f"peers[{y}][{x}][{random.randint(0, 8)}]")
                self.grid_gui.itemconfig(self.peers[y][x][random.randint(0, 8)],
                                         state="normal")
        
        self.root.update()
        self.ugid = self.root.after(75, self.cycle_grid)
    
    def cheat_grid(self):
        self.grid = self.solution[:]
        self.update_grid()
        if debug: print(f"GUI::cheat_grid(): sudoku.solve: {self.sudoku.solve()}")
    
    def show_peers_dbg(self):
        l = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        
        for y in range(9):
            for x in range(9):
                self.show_peer(x, y, l[x])
            l.insert(0, l.pop(-1))
        
    def trinity(self, e):
        if e.delta > 0:
            self.matrix_time -= 10
        else:
            self.matrix_time += 10
            
    def neo(self, e=None):
        self.in_matrix = True
        self.matrix_id = None
        self.neos = 0
        self.neos_max = 9
        self.matrix = [[[0, random.randint(-8, 0)], 0]
                         for i in range(self.neos_max)]
        self.agents = []
        self.matrix_time = 75
        self.root.bind("<MouseWheel>", self.trinity)
        
        # show_cand(Fibonacci Sequence)
        
        self.enter_matrix()
        
    def enter_matrix(self):
        """ "Neo, sooner or later you're going to realize just as I 
             did that there's a difference between knowing the path and walking 
             the path. - Morpheus"
        """
        self.hide_peer(all=True)
        
        for i in range(len(self.matrix)):
            if self.neos <= self.neos_max:
                    if self.matrix[i][1] == 0:
                        x = random.randint(0, 8)
                        while x in self.agents:
                            x = random.randint(0, 8)
                        self.agents.append(x)
                            
                        y = random.randint(-8, 0)
                        n = random.randint(1, 9)
                        
                        self.matrix[i] = [[x, y], n]
                        self.neos += 1
        
            invert = False
            trail = 0
            
            if self.matrix[i][0][1] >= 0:
                # Cascade onto grid 
                if self.matrix[i][0][1] == 0:
                    trail = 1
                elif self.matrix[i][0][1] == 1:
                    trail = 2
                elif self.matrix[i][0][1] == 2:
                    trail = 3
                elif self.matrix[i][0][1] == 3:
                    trail = 4
                
                # Cascade off grid
                elif self.matrix[i][0][1] == 8:
                    invert = True
                    trail = 4       
                elif self.matrix[i][0][1] == 9:
                    invert = True
                    trail = 3   
                elif self.matrix[i][0][1] == 10:
                    invert = True
                    trail = 2                
                elif self.matrix[i][0][1] == 11:
                    invert = True
                    trail = 1

                # Reset neo
                elif self.matrix[i][0][1] == 12:
                    self.agents.remove(self.matrix[i][0][0])
                    self.matrix[i] = [[0, 0], 0]
                    self.neos -= 1
                
                else:
                    trail = 4

                if not invert:
                    for p in range(trail):
                        self.show_peer(self.matrix[i][0][0],
                                        self.matrix[i][0][1] - p,
                                        self.matrix[i][1] - p)
                                        
                else:
                    for p in range(8, 8 - trail, -1):
                        self.show_peer(self.matrix[i][0][0],
                                        p,
                                        self.matrix[i][1] - p)

            self.matrix[i][0][1] += 1

        if self.in_matrix:
            self.matrix_id = self.root.after(self.matrix_time,
                                             self.enter_matrix)
            
        return True

    def operator(self, e=None):
        if not self.in_matrix:
            return False
        self.in_matrix = False
        try:
            self.root.after_cancel(self.matrix_id)
        except AttributeError:
            if debug: print("GUI::operator(): unhandled exception")
        self.root.unbind("<MouseWheel>")
        self.hide_cand(all=True)
        self.hide_peer(all=True)
        try:
            del self.matrix
        except:
            None




if __name__ == "__main__":
    gui = GUI()
    gui.root.mainloop()