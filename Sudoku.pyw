#!/usr/bin/env python3

import tkinter as tk
from PIL import Image, ImageTk
import math
import random
import webbrowser

debug = 0
if debug:
    import random
    import time

 
class Sudoku():
    """Functional operations for Sudoku processing.
        - AI generated code for modular development
    """
    def __init__(self, grid):
        self.grid = grid
    
    def is_valid(self, board, row, col, num):
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[start_row + i][start_col + j] == num:
                    return False
        return True
    
    def generate(self, clues=35):
        self.fill_board(self.grid)
        solution = [row[:] for row in self.grid]
        
        cells = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(cells)
        
        cells_to_remove = 81 - max(17, min(81, clues))
        removed = 0
        
        for r, c in cells:
            if removed >= cells_to_remove:
                break
            backup = self.grid[r][c]
            self.grid[r][c] = 0
            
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
    """Draw grid selection popup on drawing area."""
    def __init__(self, grid):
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

    def popup(self, e=None, callback=None, trash_callback=None, sticky=False):
        """
        Callback:
            - Calls with e.x, e.y, and selected number as arguments - aa0
        """
        self.e = e
        
        self.x = math.floor(e.x / self.width)
        self.y = math.floor(e.y / (self.height - self.y_offset))

        # Only allow one popup at a time / prevent ghost popups
        if self.wid != None:
            self.destroy()
            
        self.selection = None
        
        self.sticky = sticky
        
        self.pu = tk.Canvas(self.grid, \
                            height=self.height, \
                            width=self.width, \
                            bg="grey",\
                            bd=0, highlightthickness=0)
                            
        self.pu.bind("<Button-1>", self.click_event)
        #self.pu.bind("<Button-3>", self.click_event)
        self.pu.bind("<Motion>", self.highlight_block)
        self.pu.bind("<Escape>", self.destroy)
        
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

        # callback aa0
        if callback != None:
            if debug: print("GridSelect::popup(): callback != None - aa0")
            self.callback = callback
        
        if trash_callback != None:
            if debug: print("GridSelect::popup(): trash_callback != None - aa0")
            self.trash_callback = trash_callback

    def click_event(self, e):
        nums = [[1,2,3],[4,5,6],[7,8,9]]
        x,y = 0,0

        # Accessary menu
        if e.y < 15:
            # Delete button
            if e.x < 24:
                # <Button-1> Peers
                if self.e.num == 1:
                    # Trash callback aa0
                    self.trash_callback(self.x, self.y, "cell") # callback aa0
                    self.destroy()
                    return 
                # <Button-3> Candidates
                elif self.e.num == 3:
                    self.trash_callback(self.x, self.y, "cell")
                    self.destroy()
                    return 
            # Close button
            else:
                self.destroy()
                return
        
        # Grid number menu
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
        if not self.sticky:
            self.destroy()

        if self.callback != None: # callback aa0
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
   
    def destroy(self, e=None):
        """Destroy popup"""
        self.pu.delete(self.pu_img)
        try:
            self.pu.destroy()
        except AttributeError:
            print("GridSelect::destroy(): Unhandled exception")
        self.wid = None

class GUI:
    """GUI main()"""
    def __init__(self):
        self.root = tk.Tk()
        self.root.resizable(width=False, height=False)
        
        # +6 for unit seperation
        self.grid_width = 456 + 6
        self.grid_height = 456 + 6
        
        if debug: self.root.geometry("466x466+1998+350")
        
        # GUI settings
        self.sticky_popup = tk.BooleanVar()
        self.sticky_popup = False
        
        # Grid variables
        self.block_w = 50
        self.block_h = 50
        
        # Vanilla list for reset
        self.vanilla_grid = [[0] * 9 for _ in range(9)]
        self.vanilla_lock = [[False] * 9 for _ in range(9)]
        self.vanilla_cands = [[[]] * 9 for _ in range(9)]
        
        # Functional list's
        self.grid = self.vanilla_grid
        self.grid_lock = self.vanilla_lock
        self.grid_cands = self.vanilla_cands
        
        self.update_loop = False
        
        self.sudoku = Sudoku(self.grid)
        
        # GUI iid's
        self.candidates = [[[None for _ in range(9)]
                                  for _ in range(9)]
                                  for _ in range(9)]
                                  
        self.peers_blk = [[[None for _ in range(9)]
                                 for _ in range(9)]
                                 for _ in range(9)]
                                 
        self.peers_blu = [[[None for _ in range(9)]
                                 for _ in range(9)]
                                 for _ in range(9)]
        
        # Candidate images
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
        
        # Peer images black
        self.peer_img_blk = [None for i in range(9)]
        self.peer_img_blk[0] = tk.PhotoImage(file="img/peer-1.gif")
        self.peer_img_blk[1] = tk.PhotoImage(file="img/peer-2.gif")
        self.peer_img_blk[2] = tk.PhotoImage(file="img/peer-3.gif")
        self.peer_img_blk[3] = tk.PhotoImage(file="img/peer-4.gif")
        self.peer_img_blk[4] = tk.PhotoImage(file="img/peer-5.gif")
        self.peer_img_blk[5] = tk.PhotoImage(file="img/peer-6.gif")
        self.peer_img_blk[6] = tk.PhotoImage(file="img/peer-7.gif")
        self.peer_img_blk[7] = tk.PhotoImage(file="img/peer-8.gif")
        self.peer_img_blk[8] = tk.PhotoImage(file="img/peer-9.gif")
        
        # Peer images blue
        self.peer_img_blu = [None for i in range(9)]
        self.peer_img_blu[0] = tk.PhotoImage(file="img/peer-1-blue.gif")
        self.peer_img_blu[1] = tk.PhotoImage(file="img/peer-2-blue.gif")
        self.peer_img_blu[2] = tk.PhotoImage(file="img/peer-3-blue.gif")
        self.peer_img_blu[3] = tk.PhotoImage(file="img/peer-4-blue.gif")
        self.peer_img_blu[4] = tk.PhotoImage(file="img/peer-5-blue.gif")
        self.peer_img_blu[5] = tk.PhotoImage(file="img/peer-6-blue.gif")
        self.peer_img_blu[6] = tk.PhotoImage(file="img/peer-7-blue.gif")
        self.peer_img_blu[7] = tk.PhotoImage(file="img/peer-8-blue.gif")
        self.peer_img_blu[8] = tk.PhotoImage(file="img/peer-9-blue.gif")

        self.notify_close = tk.PhotoImage(file="img/notify-close.gif")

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
            #self.daily.add_command(label="USA Today", command=None)
            self.daily.add_command(label="Washington Post", command=None)
            self.daily.add_command(label="AARP", command=None)
            self.daily.add_command(label="Sudoku.com", command=None)
            self.daily.add_command(label="sudokuwiki.org", command=None)
            self.daily.add_command(label="dailysudoku.com", command=None)
            self.daily.add_command(label="daily-sudoku.com", command=None)
            self.menubar.add_cascade(label="Daily", menu=self.daily)

        # Settings            
        self.settings = tk.Menu(self.menubar, tearoff=0)
            
        self.settings.add_checkbutton(label="Sticky Popup",
                                      variable=self.sticky_popup,
                                      onvalue=True,
                                      offvalue=False,
                                      command=self.sticky_toggle)
        if debug:
            self.ls = tk.Menu(self.settings, tearoff=0)
            self.ls.add_command(label="1x", command=None)
            self.ls.add_command(label="2x", command=None)
            self.ls.add_command(label="5x", command=None)
            self.settings.add_cascade(label="Reduce Speed", menu=self.ls)
            
            self.settings.add_command(label="Solve Loop", command=None)
            self.settings.add_command(label="Theme", command=None)
            
        self.menubar.add_cascade(label="Settings", menu=self.settings)
        
        # About Me
        self.about = tk.Menu(self.menubar, tearoff=0)
        self.about.add_command(label="About Sudoku", command=self.about_sudoku)
        self.about.add_separator()
        self.about.add_command(label="About Me", command=self.about_me)
        self.menubar.add_cascade(label="About", menu=self.about)
        
        # Debug methods
        if debug:
            self.debug = tk.Menu(self.menubar, tearoff=0)
            self.debug.add_command(label="debug_()", command=self.debug_)
            self.debug.add_command(label="print_matrix()", 
                command=self.print_matrix)
            self.debug.add_command(label="update_grid()", 
                command=self.update_grid)
            self.debug.add_command(label="reset_grid()", 
                command=self.reset_grid)
            self.debug.add_separator()
            self.debug.add_command(label="clear_grid()",
                command=self.clear_grid)
            self.debug.add_command(label="show_cand(all)",
                command=lambda : self.show_cand(all=True))
            self.debug.add_command(label="hide_cand(all)",
                command=lambda : self.hide_cand(all=True))
            self.debug.add_command(label="show_peers_dbg()",
                command=self.show_peers_dbg)
            self.debug.add_command(label="hide_peer(all)",
                command=lambda : self.hide_peer(all=True))
            self.debug.add_separator()
            self.debug.add_command(label="neo()",
                command=self.neo)
            self.debug.add_command(label="operator()",
                command=self.operator)
            self.menubar.add_cascade(label="Debug", menu=self.debug)
            
        self.root.config(menu=self.menubar)
     
        self.__draw_grid__()
        self.__draw_candidates__()
        self.__draw_peers__()
        
        self.__events__()
        
    def __draw_grid__(self):
        """Draw grid
            9x9, 1px peer separator, 3px unit separator"""
        self.grid_bd = tk.Canvas(self.root, width=self.grid_width + 4,
                                 height=self.grid_height + 4,
                                 bd=0, highlightthickness=0)
        self.grid_bd.pack()
        
        # North and West aestetic border lines
        self.grid_bd.create_line(0, 0, self.grid_width + 4, 0, fill="#a0a0a0")
        self.grid_bd.create_line(0, 1, self.grid_width + 4, 1, fill="#a0a0a0")
        self.grid_bd.create_line(0, 0, 0, self.grid_height + 4, fill="#a0a0a0")
        self.grid_bd.create_line(1, 0, 1, self.grid_height + 4, fill="#a0a0a0")
        
        # East and South aestetic border lines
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
        
        # Draw grid
        self.grid_gui = tk.Canvas(self.grid_bd, width=self.grid_width,
                              height=self.grid_height,
                              bd=0, highlightthickness=0)
        self.grid_bd.create_window(2, 2, anchor="nw", window=self.grid_gui)
        self.grid_select = GridSelect(self.grid_gui)
        
        x = 0
        y = 0
        m = x
        
        for i in range(1, 9):
            m += self.block_w
            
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
        - y: 1 px margin, 3px padding"""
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
                                                       tags=("candidates",
                                                             f"candidates-{xi}x{yi}"))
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
                    self.peers_blk[y][x][n] = self.grid_gui.create_image(
                                                xx + (w / 2),
                                                yy + (h / 2),
                                                image=self.peer_img_blk[n],
                                                state="hidden",
                                                tags=("peers", 
                                                      "peers-blk",
                                                      f"peer-{x}x{y}"))
                    self.peers_blu[y][x][n] = self.grid_gui.create_image(
                                                xx + (w / 2),
                                                yy + (h / 2),
                                                image=self.peer_img_blu[n],
                                                state="hidden",
                                                tags=("peers", 
                                                      "peers-blu",
                                                      f"peer-{x}x{y}"))
                
                xx += w + (xp * 2) + 1
            
            xx = xp
            yy += h + 9 + 1
    
    def __events__(self):
        # callback aa0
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
        
        self.grid_select.popup(e, self.toggle_peer, self.hide_peer) # callback aa0
        
    def btn_3_event(self, e):
        xy = self.xy2grid(e.x, e.y)
        if self.grid_lock[xy[1]][xy[0]]:
            return
            
        if self.sticky_popup: # callback aa0
            self.grid_select.popup(e, self.toggle_cand, self.hide_cand, sticky=True)
        else:
            self.grid_select.popup(e, self.toggle_cand, self.hide_cand)

    def sticky_toggle(self):
        if self.sticky_popup:
            self.sticky_popup = False
            
        else:
            self.sticky_popup = True
        
        self.grid_select.destroy()    
        return True

    # GUI Support Methods
    def update_grid(self):
        self.clear_grid()
        
        for y in range(len(self.grid)):
            for x in range(len(self.grid)):
                if self.grid[y][x] != 0:
                    self.show_peer(x, y)

    def clear_unit(self, x, y, type=None):
        if type == "cand":
            for i in range(9):
                self.hide_cand(x, y, cell=True)
            return True
        
        elif type == "peer":
            self.hide_peer(x, y)
            return True

        for i in range(9):
            self.hide_cand(x, y, cell=True)
        self.hide_peer(x, y)
        return True                    

    def clear_grid(self):
        """Clear grid of candidates and peers"""
        self.update_loop = False
        self.hide_cand(n="all")
        self.hide_peer(n="all")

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

    def show_cand(self, x=None, y=None, n=None, all=False):
        if all:
            self.grid_gui.itemconfig("candidates", state="normal")
                                             
        else:
            if debug:
                print(f"GUI::show_cand(): x{x} y{y} num{n}")
            
            xy = self.xy2grid(x, y)
            self.grid_gui.itemconfig(self.candidates[xy[1]][xy[0]][n-1], 
                                     state="normal")
        
    def hide_cand(self, x=None, y=None, n=None):
        if n == "all":
            self.grid_gui.itemconfig("candidates", state="hidden")
        
        elif n == "cell":
            self.grid_gui.itemconfig(f"candidates-{x}x{y}", state="hidden")
                
        elif is_integar(n):
            self.grid_gui.itemconfig(self.candidates[y][x][n-1], 
                                     state="hidden")
        else:
            print(f"GUI::hide_cand(): invalid input x:{x} y:{y} n:{n}")
            
    def toggle_peer(self, x, y, n):
        xy = self.xy2grid(x, y)
        x = xy[0]
        y = xy[1]
        
        state = self.grid_gui.itemcget(self.peers_blu[xy[1]][xy[0]][n-1], \
                                "state")
        
        self.grid_gui.itemconfig(self.peers_blu[y][x][self.grid[y][x] - 1],
                                 state="hidden")

        if state == "normal":
            self.grid[y][x] = 0
            state = "hidden"
            
        elif state == "hidden":
            self.grid[y][x] = n
            state = "normal"

        self.grid_gui.itemconfig(self.peers_blu[y][x][n-1], 
                                state=state)

    def show_peer(self, x, y, n=None):
        # Define color by grid_lock
        if self.grid_lock[y][x]:
            peers = self.peers_blk
        else:
            peers = self.peers_blu
            
        if n == None and self.grid[y][x] != 0:
            peer = peers[y][x][self.grid[y][x] - 1]
        elif n != None:
            peer = peers[y][x][n-1]
        else:
            if debug: print("GUI:show_peer(): Unhandled exception")
            return False
        
        self.grid_gui.itemconfig(peer, state="normal")
        
        return True
        
    def hide_peer(self, x=None, y=None, n=None):
        if n == "all":
            self.grid_gui.itemconfig("peers", state="hidden")
        elif n == "cell":
            self.grid_gui.itemconfig(f"peer-{x}x{y}", state="hidden")
        else:
            xy = self.xy2grid(x, y)
            self.grid[y][x] = 0
            self.grid_gui.itemconfig(f"peer-{x}x{y}", 
                                     state="hidden")

    def xy2grid(self, x, y):
        """Given xy geometry coordinates, return the grid location.
            - Returns (x, y)
            
            Note:
             - If x,y are already grid coordinates, (0, 0) is defaulted."""   
        # Exclude grid lines on x
        if x > 50:
            x -= 1
        if x > 101:
            x -= 1
            
        if x > 152:
            x -= 1
        if x > 153:
            x -= 1
        if x > 154:
            x -= 1
        
        if x > 205:
            x -= 1
        if x > 256:
            x -= 1
            
        if x > 307:
            x -= 1
        if x > 308:
            x -= 1
        if x > 309:
            x -= 1
            
        if x > 360:
            x -= 1
        if x > 411:
            x -= 1
            
        # Extend grid lines on y
        if y > 50:
            y -= 1
        if y > 101:
            y -= 1
            
        if y > 152:
            y -= 1
        if y > 153:
            y -= 1
        if y > 154:
            y -= 1
        
        if y > 205:
            y -= 1
        if y > 256:
            y -= 1
            
        if y > 307:
            y -= 1
        if y > 308:
            y -= 1
        if y > 309:
            y -= 1
            
        if y > 360:
            y -= 1
        if y > 411:
            y -= 1
        
        
        xx = math.floor(x / self.block_w)
        yy = math.floor(y / self.block_h)
        
        if debug: print(f"GUI::xy2grid(): x{xx}y{yy}")
            
        return (xx, yy)
    
    def grid2xy(self, x, y):
        """Given xy grid location return the geometry coordinates."""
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

    def notify(self, text):
        """Display a notification window in top left of grid."""
        notify = self.grid_gui.create_rectangle(5, 3, 300, 35, fill="grey")
        
        txt = self.grid_gui.create_text(88, 17, text=text, font=("Arial", 20))

        #close = self.grid_gui.create_image(290, 17, image=self.notify_close)
        
        def delete_notify():
            i = [notify, txt]
            for e in i:
                self.grid_gui.delete(e)
            
        self.root.after(3000, delete_notify)

    def input_string(self):
        """TopLevel() to provide Input String functionality"""
        ips = tk.Toplevel(self.root)
        ips.wm_resizable(width=False, height=False)

        x = self.root.winfo_x()
        y = self.root.winfo_y()
        ips.geometry(f"406x182+{x + 10}+{y + 93}")
        
        """File Menu
        """
        def arto_inkala():
            """ Arto Inkala Sudoku"""
            self.draw_string("800000000003600000070090200050007000000045700000100030001000068008500010090000400")
            ips.destroy()
            
        def al_escargo():
            """Al Escargo Sudoku"""
            self.draw_string("100007090030020008009600500005300900010080002600004000300000010040000007007000300")
            ips.destroy()
            
        def howard_gardens():
            """Howard Gardens Sudoku"""
            None        
            
        file = tk.Menu(ips)

        fm = tk.Menu(file, tearoff=0)
        fm.add_command(label="Arto Inkala", command=arto_inkala)
        fm.add_command(label="Al Escargot", command=al_escargo)
        #fm.add_command(label="Howard Garns - Number Place", 
        #    command=howard_gardens)
        file.add_cascade(label="Famous", menu=fm)
        
        ips.config(menu=file)

        """Text Area
        """
        input = tk.Text(ips, width=50, height=11, undo=True, maxundo=40)
        input.grid(row=0, column=0)
        input.focus()
        
        def right_click(e):
            # TODO: Move cursor to insert at xy of right click event
            def copy():
                self.root.clipboard_clear()
                self.root.clipboard_append(input.selection_get())
                
            def paste():
                # Clear selection
                try:
                    input.delete(tk.SEL_FIRST, tk.SEL_LAST)
                except tk.TclError:
                    if debug: print(f"GUI::input_string(): nothing selected")
                
                # Insert
                input.insert(tk.INSERT, self.root.clipboard_get())
                input.edit_separator()
                
            def clear():
                # Clear selection
                try:
                    input.delete(tk.SEL_FIRST, tk.SEL_LAST)
                # Clear Text()
                except tk.TclError:
                    input.delete("0.0", tk.END)
                    
                input.edit_separator()
                
            menu = tk.Menu(ips, tearoff=0)
            menu.add_command(label="Copy", command=copy)
            menu.add_command(label="Paste", command=paste)
            menu.add_separator()
            menu.add_command(label="Clear", command=clear)
            
            menu.post(e.x_root, e.y_root)
            
        ips.bind("<Button-3>", right_click)

        """OK Button
        """
        def btn_event(e=None):
            inp = input.get("0.0", tk.END)
            if len(inp) < 81:
                # Spaces required due to scope of function in parent method
                self.notify("         String length < 81 ")
                
            ret = self.draw_string(inp)
            
            # Do nothing until input is entered
            if not ret:
                return
            else:
                ips.destroy()
            
        ok = tk.Button(ips, text="Ok", width=5, height=1, 
                       command=btn_event)
        ok.grid(row=0, column=0, sticky="SE")
     
    def draw_string(self, string):
        """Draw input string on grid
        
        TODO: Decide on the best behavior for hard numbers.."""
        if len(string) <= 1:
            return False
            
        # Clean string and cast to int
        c_str = ""
        for c in string:
            try:
                int(c)
            except ValueError:
                continue
            else:
                c_str += c
        string = str(c_str)

        # Draw string
        self.clear_grid()
        self.reset_grid()
        step = 0

        for y in range(9):
            for x in range(9):
                self.grid[y][x] = int(string[step:step+1])
                step += 1
   
                if self.grid[y][x] != 0:
                    self.show_peer(x, y, self.grid[y][x])

        return True
        
    def output_string(self):
        g_str = ""
        
        for y in range(9):
            for x in range(9):
                g_str += str(self.grid[y][x])
                
        self.root.clipboard_clear()
        self.root.clipboard_append(g_str)
        
        self.notify("Copied grid.")
        
        return True 
        
    # Sudoku Methods
    def generate(self, e=None, string=None):
        self.reset_grid()
        self.solution = self.sudoku.generate()
        print(self.solution)
        
        if string != None:
            for c in string:
                self.grid()
        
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
        if not self.is_full():
            self.notify("Impartial grid.")
            return False
            
        r = self.sudoku.solve()
        
        # True
        if r:
            self.notify("Solved: True")
        # False
        else:
            self.notify("Solved: False")
            
        self.update_grid()

    def is_full(self):
        """Check if grid is full. Boolean."""
        peer_cnt = 0
        
        for y in range(9):
            for x in range(9):
                if self.grid[y][x] != 0:
                    peer_cnt += 1
                
        if peer_cnt < 81:
            return False
        
        return True
     
    def reset_grid(self):
        for y in range(9):
            for x in range(9):
                self.grid[y][x] = 0
                self.grid_lock[y][x] = False
                
        return True
        
    # About Methods      
    def about_sudoku(self):
        blob = """Sudoku is a logic-based number puzzle played on a 9×9 grid divided into nine 3×3 boxes, where you fill in the digits 1 through 9 without repeating any digit in a row, column, or box. Even though it uses numbers, it requires zero math—just pure deduction.


How It Works
\tFill a 9×9 grid of 81 squares with the numbers 1 through 9 so every row, every column, and every 3×3 box contains each digit once with no repeats. No math is needed—it is purely a game of logic and elimination.


Core Rules
\t• Rows and columns: Each of the 9 horizontal rows and 9 vertical columns must hold the numbers 1–9 once.
\t• 3×3 boxes: The grid is split into nine 3×3 boxes marked by bold lines, and each box must also hold 1–9 once.
\t• Starting clues: Puzzles start with some numbers already filled in; more starting numbers usually mean an easier puzzle, and a standard Sudoku has one unique solution.
\t• No guessing: Use logic to rule out spots rather than guessing. 


Beginner Steps & Tips
\t• Look for nearly full lines or boxes: Check rows, columns, or 3×3 boxes missing just one or two numbers, then place what is left.
\t• Scan one number at a time: Pick a number (like 7) and scan rows and columns already holding a 7 to block out spots in nearby boxes.
\t• Jot down pencil marks: Write small candidate numbers in empty squares when a few digits might fit, then cross them out as you place more numbers.
\t• Switch spots when stuck: Move to another box or number if you hit a wall, and check out Sudoku.com's beginner rules guide or The New York Times' beginner solving guide for extra walkthroughs.
"""

        self.about_sdku = tk.Toplevel(self.root)
        self.about_sdku.geometry(f"600x450+{self.grid_gui.winfo_rootx()}+{self.grid_gui.winfo_rooty()}")
        self.about_sdku.title("About Sudoku")
        
        t_box = tk.Text(self.about_sdku, height=28)
        t_box.insert("0.0", blob)
        t_box.config(state="disabled")
        t_box.pack(fill=tk.BOTH, expand=1)
        
    def about_me(self):
        about_x = 250
        about_y = 330
        
        about = tk.Toplevel(self.root, takefocus="true")
        about.attributes("-topmost", "false")
        if debug: about.bind("<Destroy>", self.operator)

        about.withdraw()
        about.update()
        about.resizable("false", "false")
        about.attributes("-toolwindow", True)

        # Center the about me on parent window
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
        
        image = Image.open("./img/newspaper-sudoku.jpg")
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
        
        subver_lbl = tk.Label(about, text="0.3.3")
        subver_lbl.pack()
        
        # Line Break
        lb3 = tk.Label(about)
        lb3.pack()
        
        # Author Information
        author_lbl = tk.Label(about, text="Tom Smith", justify="left")
        author_lbl.pack()
        if debug: author_lbl.bind("<Double-1>", self.neo)
        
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
        #print("self.vanilla__cands")
        #print("###---------------------------------------------------------------###")
        
        None 
        
    def print_matrix(self):
        print("  self.grid:", end="")
        print(f"{' ' * 22}", end="")
        print("self.grid_lock")
        
        # grid index at top
        print("    ", end="")
        for i in range(9):
            if i == 3:
                print("  ", end="")
            elif i == 6:
                print("  ", end="")
            print(f"{i} ", end="")
        
        print("          ", end="")
        
        for i in range(9):
            if i == 3:
                print("  ", end="")
            elif i == 6:
                print("  ", end="")
            print(f"{i} ", end="")
        print()
        print("  +-------+-------+-------+", end="")
        print("       +-------+-------+-------+")
        
        # Print grids
        for y in range(len(self.grid)):
            print(f"{y} | ", end="")
            
            # self.grid
            for x in range(len(self.grid[y])):
                print(f"{self.grid[y][x]} ", end="")
                
                if x == 2 or x == 5:
                    print("| ", end="")
                
                if x == 8:
                    print("|", end="")
            
            # self.grid_lock
            print(f"   {y}   | ", end="")
            for x in range(len(self.grid_lock)):
                if self.grid_lock[y][x]:
                    print("1 ", end="")
                else:
                    print("0 ", end="")
                
                if x == 2 or x == 5:
                    print("| ", end="")
                
                if x == 8:
                    print(f"| {y}")
                
            if y == 2 or y == 5:
                print("  +-------+-------+-------+", end="")
                print("       +-------+-------+-------+")
                
        print("  +-------+-------+-------+", end="")
        print("       +-------+-------+-------+")
        
        # grid index at bottom
        print("    ", end="")
        for i in range(9):
            if i == 3:
                print("  ", end="")
            elif i == 6:
                print("  ", end="")
            print(f"{i} ", end="")
        
        print("          ", end="")
        
        for i in range(9):
            if i == 3:
                print("  ", end="")
            elif i == 6:
                print("  ", end="")
            print(f"{i} ", end="")
        print()
        print()
    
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
        
        self.clear_grid()
        
        self.enter_matrix()
        
    def enter_matrix(self):
        """A witty saying proves nothing.
            - Voltaire"""
        self.hide_peer(n="all")
        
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
                if self.matrix[i][0][1] == 0:
                    trail = 1
                elif self.matrix[i][0][1] == 1:
                    trail = 2
                elif self.matrix[i][0][1] == 2:
                    trail = 3
                elif self.matrix[i][0][1] == 3:
                    trail = 4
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
        self.hide_cand(n="all")
        self.hide_peer(n="all")
        try:
            del self.matrix
        except:
            None




if __name__ == "__main__":
    gui = GUI()
    gui.root.mainloop()