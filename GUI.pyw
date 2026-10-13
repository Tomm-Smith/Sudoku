#!/usr/bin/env python3

"""


Notes:
- 500x500 playing area
- Detachable, attachable, and right/left click number placement options. 
- Right/Left click options would show a number drop down respectively with left
  being answers and right being notes.
  EASTER EGG: 
- Solving should actively show the number changes as the algorithm works.
    - Enable/Disable
    - Speed control
"""

import tkinter as tk
import math

debug = True


class CustomPopup(tk.Canvas):
    """
    TODO:
    - Incorporate window dimensions from the parent. EG. Class argument
    - pass self.candidates to class for highlighting the populated candidates
      and disabling selection.
    - Right click on selection to select multiple, though this should be disablable
    
    # BUGS

    """
    def __init__(self, root):
        super().__init__(root)
        
        self.width = 50
        self.height = 50
        
        self.root = root
        self.selection = None
        self.cand_slct_bg = tk.PhotoImage(file="img/cand-select.gif")
        
        self.x = None
        self.y = None
        
        self.callback = None
        
        # Prevent ghost popups
        self.wid = None

    def popup(self, e=None, callback=None):
        """
        Callback:
            - Calls with e.x, e.y, and selected number as arguments
        """
        # Only allow one popup at a time
        if self.wid != None:
            self.popup_destroy()
            
        self.x = e.x
        self.y = e.y
        self.selection = None
        
        self.pu = tk.Canvas(self.root, \
                            height=self.height, width=self.width, \
                            bg="grey",\
                            bd=0, highlightthickness=0)
                            
        self.pu.bind("<Button-1>", self.left_click)
        self.pu.bind("<Motion>", self.highlight_block)
        # BUG: Decide a better way of doing this. The popup window behaves 
        #   better when persistant. However, with right/left click bound, what is
        #   the answer for an intuitive <Esc> without choosing a selection?
        #   - Click again in the same unit?
        self.pu.bind("<Leave>", self.popup_destroy)
        
        root_w = self.root.winfo_width()
        root_h = self.root.winfo_height()
        
        # +23 to accomodate for the x2, 1px seperators
        x = e.x + 23
        y = e.y + 23
        
        # Prevent East-South side fall off canvas
        if (e.x + self.width) > root_w:
            x = e.x - (self.width / 2) + 4
        
        if (e.y + self.height) > root_h:
            y = e.y - (self.width / 2) + 4
        
        self.wid = self.root.create_window(x, y, window=self.pu)
        self.pu_img = self.pu.create_image(25, 25, image=self.cand_slct_bg)

        if callback != None:
            # DEBUG
            print("CustomPopup::popup(): callback != None: line 96")
            self.callback = callback
            
    def left_click(self, e):
        nums = [[1,2,3],[4,5,6],[7,8,9]]
        
        x = math.floor(e.x / 16)
        y = math.floor(e.y / 16)
                
        print(f"x{x}y{y} r{nums[y][x]}")

        self.selection = nums[y][x]
        self.popup_destroy()

        if self.callback != None:
            # DEBUG
            print("CustomPopup::left_click(): callback != None: line 111")
            self.callback(self.x, self.y, nums[y][x])
            
        return True
        
    def highlight_block(self, e):
        self.pu.delete("highlight")
        
        x = 0
        y = 0

        if e.x <= 16:
            x = 0
        elif e.x > 16 and e.x <= 32:
            x = 17
        elif e.x > 32:
            x = 34

        if e.y <= 16:
            y = 0
        elif e.y > 16 and e.y <= 32:
            y = 17
        elif e.y > 32:
            y = 34

        for i in range(16):
            self.pu.create_line(x, y+i, x+16, y+i, fill="red", tags="highlight")
        self.pu.tag_raise(self.pu_img)
           
    def popup_destroy(self, e=None):
        self.pu.delete(self.pu_img)
        self.pu.destroy()
        self.wid = None

class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.resizable(width=False, height=False)
        
        # +6 for unit seperation
        self.grid_x = 456 + 6
        self.grid_y = 456 + 6
        
        self.block_x = 50
        self.block_y = 50
        
        self.grid = [[0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8]
                    ]
        
        # Populate a 3 dimensional list containing peer candidates[y][x][c]
        self.candidates = [[[None for _ in range(9)] \
                                  for _ in range(9)] \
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
        
        # Image garbage collection
        img_g = []
        
        ### GUI Methods
        self.__gui__()
           
    def __gui__(self):
        self.menubar = tk.Menu(self.root)
        
        # File
        self.file = tk.Menu(self.menubar, tearoff=0)
        self.file.add_command(label="Open", command=None)
        self.file.add_command(label="Close", command=None)
        self.menubar.add_cascade(label="File", menu=self.file)
        
        # Daily
        self.daily = tk.Menu(self.menubar, tearoff=0)
        self.daily.add_command(label="New York Times", command=None)
        self.daily.add_command(label="USA Today", command=None)
        self.daily.add_command(label="Washington Post", command=None)
        self.daily.add_command(label="AARP", command=None)
        self.daily.add_command(label="Sudoku.com", command=None)
        self.daily.add_command(label="dailysudoku.com", command=None)
        self.daily.add_command(label="daily-sudoku.com", command=None)
        self.menubar.add_cascade(label="Daily", menu=self.daily)

        # Settings
        self.settings = tk.Menu(self.menubar, tearoff=0)
        # Drop down
        self.settings.add_command(label="Loop Speed", command=None)
        self.settings.add_command(label="Solve Loop", command=None)
        # Drop down
        self.settings.add_command(label="Theme", command=None)
        self.menubar.add_cascade(label="Settings", menu=self.settings)
        
        # About Me
        self.about = tk.Menu(self.menubar, tearoff=0)
        self.about.add_command(label="About Me", command=None)
        self.menubar.add_cascade(label="About", menu=self.about)
        
        # Debug
        if debug:
            self.debug = tk.Menu(self.menubar, tearoff=0)
            self.debug.add_command(label="debug_()", command=self.debug_)
            self.debug.add_command(label="Show Cands", \
                command=lambda : self.show_cand(None, True))
            self.debug.add_command(label="Hide Cands", \
                command=lambda : self.hide_cand(None, True))
            self.menubar.add_cascade(label="Debug", menu=self.debug)
            
        self.root.config(menu=self.menubar)
        
        ### Draw grid and supporting images
        self.__draw_grid__()
        self.__draw_candidates__()
        self.hide_cand(all=True)
        
        # Candidate right-click menu selection
        self.cand_menu = tk.Menu(self.grid_gui, tearoff=0)
        self.cand_menu.add_command(label=" ", \
                                command=lambda : self.right_click_actn(False))
        self.cand_menu.add_command(label="1", \
                                command=lambda : self.right_click_actn(1))
        self.cand_menu.add_command(label="2", \
                                command=lambda : self.right_click_actn(2))
        self.cand_menu.add_command(label="3", \
                                command=lambda : self.right_click_actn(3))
        self.cand_menu.add_command(label="4", \
                                command=lambda : self.right_click_actn(4))
        self.cand_menu.add_command(label="5", \
                                command=lambda : self.right_click_actn(5))
        self.cand_menu.add_command(label="6", \
                                command=lambda : self.right_click_actn(6))
        self.cand_menu.add_command(label="7", \
                                command=lambda : self.right_click_actn(7))
        self.cand_menu.add_command(label="8", \
                                command=lambda : self.right_click_actn(8))
        self.cand_menu.add_command(label="9", \
                                command=lambda : self.right_click_actn(9))
        
        ### Events
        self.__events__()
        
    def __draw_grid__(self):
        ### Draw grid border
        self.grid_bd = tk.Canvas(self.root, width=self.grid_x + 4, \
                                 height=self.grid_y + 4, \
                                 bd=0, highlightthickness=0)
        self.grid_bd.pack()
        
        # North and West grey border lines
        self.grid_bd.create_line(0, 0, self.grid_x + 4, 0, fill="#a0a0a0")
        self.grid_bd.create_line(0, 1, self.grid_x + 4, 1, fill="#a0a0a0")
        self.grid_bd.create_line(0, 0, 0, self.grid_y + 4, fill="#a0a0a0")
        self.grid_bd.create_line(1, 0, 1, self.grid_y + 4, fill="#a0a0a0")
        
        # East and South white border lines
        self.grid_bd.create_line(self.grid_x + 2, 2, \
                                 self.grid_x + 2, self.grid_y + 3, \
                                 fill="#a0a0a0")
        self.grid_bd.create_line(self.grid_x + 3, 2, \
                                 self.grid_x + 3, self.grid_y + 4, \
                                 fill="#a0a0a0")
        self.grid_bd.create_line(2, self.grid_y + 2, \
                                 self.grid_x + 2, self.grid_y + 2, \
                                 fill="#a0a0a0")
        self.grid_bd.create_line(2, self.grid_y + 3, \
                                 self.grid_x + 3, self.grid_y + 3, \
                                 fill="#a0a0a0")
        
        ### Draw grid
        self.grid_gui = tk.Canvas(self.grid_bd, width=self.grid_x, \
                              height=self.grid_y, \
                              bd=0, highlightthickness=0)
        self.grid_bd.create_window(2, 2, anchor="nw", window=self.grid_gui)
        self.c_pu = CustomPopup(self.grid_gui)
        
        x = 0
        y = 0
        m = x
        
        for i in range(1, 9):
            m += self.block_x
            
            # Peer dividors
            self.grid_gui.create_line(m, y, m, self.grid_y)
            self.grid_gui.create_line(x, m, self.grid_x, m)

            # 3px unit dividors
            if i == 3 or i == 6:
                self.grid_gui.create_line(m + 1, y, m + 1, self.grid_y)
                self.grid_gui.create_line(m + 2, y, m + 2 , self.grid_y)
                self.grid_gui.create_line(x, m + 1, self.grid_x, m + 1)
                self.grid_gui.create_line(x, m + 2, self.grid_x, m + 2)
                
                m += 2
            
            m += 1

    def __draw_candidates__(self):
        """
        - 10x12 candidate blocks
        - 5px padding on x
        - 1 px margin, 3px padding on y
        """
        x = 5
        y = 4

        xs = 0
        ys = 0
        
        xx = x
        yy = y
        
        # Loop grid y
        for gy in range(1, 10):
            xp = 0
            xs = 0
            
            # Loop grid x
            for gx in range(1, 10):
                # Candidate step
                step = 0
                
                # Loop xy in unit and draw candidate image
                for _ in range(3): 
                    for _ in range(3):
                        # xx + img offset + x padding(3px separator)
                        self.candidates[ys][xs][step] = self.grid_gui.create_image( \
                                                       xx + (10 / 2) + xp, \
                                                       yy + (12 / 2), \
                                                       image=self.cand_img[step],
                                                       tags="candidates")
                        step += 1
                        # 1/2 img width + 5px padding for spacing
                        xx += 15
                    
                    # Reset x, increment y in unit
                    xx = 51 * (gx - 1) + x
                    yy += 15
                
                # self.candidates index increment
                xs += 1 if gx < 10 else 0
                
                # Increment x, reset y on grid
                xx = 51 * gx + x
                yy = 51 * (gy - 1) + y
            
                # 3px unit separator
                if gx == 3 or gx == 6:
                    xp += 2
            
            # self.candidate index increment
            ys += 1 if gy < 10 else 0
            
            # 3px unit separator        
            if gy == 3 or gy == 6:
                y += 2
            
            # Reset x, increment y on grid
            xx = x
            yy = 51 * gy + y
    
    def __events__(self):
        self.grid_gui.bind("<Button-1>", \
            lambda e : self.c_pu.popup(e, self.show_cand))
        self.grid_gui.bind("<Button-3>", self.c_pu.popup)

    def right_click(self, e):
        self.cand_menu.post(e.x_root, e.y_root)

    def right_click_actn(self, c):
        self.hide_cand(c)
    
    def popup_left_click(self):
        None
    
    def show_cand(self, x, y, num, all=False):
        if all:
            self.grid_gui.itemconfig("candidates", state="normal")
                                             
        else:
            # DEBUG
            print(f"x{x} y{y} num{num}")
            
            #self.grid_gui.itemconfig(c, state="normal")
        
    def hide_cand(self, c=None, all=False):
        if all:
            self.grid_gui.itemconfig("candidates", state="hidden")
            
        else:
            self.grid_gui.itemconfig(c, state="hidden")

    def generate(self):
        None
        
    def solve(self):
        None
    
    ### DEV ###
    def cndt_slct(self):
        """ A method to create a popup window for selecting candidate numbers.
        
        """
        
    
    ### DEBUG ###
    def debug_(self):
        print(self.candidates)

    def pointer_coords(self):
        if self.debug.p_coords == True:
            self.root.unbind("<Button-1>")
        else:
            self.root.bind("<Button-1>", self.pointer_coords)

  
if __name__ == "__main__":
    gui = GUI()
    gui.root.mainloop()