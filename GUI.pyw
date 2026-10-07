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
debug = True

class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.resizable(width=False, height=False)
        
        # +6 for unit seperation
        self.grid_x = 456 + 6
        self.grid_y = 456 + 6
        
        self.block_x = 50
        self.block_y = 50
        
        self.grid = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                     [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
                    ]
        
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
            self.debug.add_command(label="draw_cands()", command=self.debug_)
            self.menubar.add_cascade(label="Debug", menu=self.debug)
            
        self.root.config(menu=self.menubar)
        
        ### Call GUI drawing methods
        self.__draw_grid__()
        self.__draw_candidates__()
    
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
        self.grid = tk.Canvas(self.grid_bd, width=self.grid_x, \
                              height=self.grid_y, \
                              bd=0, highlightthickness=0)
        self.grid_bd.create_window(2, 2, anchor="nw", window=self.grid)
        
        x = 0
        y = 0
        m = x
        
        for i in range(1, 9):
            m += self.block_x
            
            # Peer dividors
            self.grid.create_line(m, y, m, self.grid_y)
            self.grid.create_line(x, m, self.grid_x, m)

            # 3px unit dividors
            if i == 3 or i == 6:
                self.grid.create_line(m + 1, y, m + 1, self.grid_y)
                self.grid.create_line(m + 2, y, m + 2 , self.grid_y)
                self.grid.create_line(x, m + 1, self.grid_x, m + 1)
                self.grid.create_line(x, m + 2, self.grid_x, m + 2)
                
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

        xx = x
        yy = y
        
        for gy in range(1, 10):
            xp = 0
            
            for gx in range(1, 10):
                # Peer population
                step = 0
                
                for _ in range(3): 
                    for _ in range(3):
                        self.grid.create_image(xx + (10 / 2) + xp, \
                                               yy + (12 / 2), \
                                               image=self.cand_img[step])
                        step += 1
                        xx += 15
                    
                    xx = 51 * (gx - 1) + x
                    yy += 15
                
                xx = 51 * gx + x
                yy = 51 * (gy - 1) + y
            
                if gx == 3 or gx == 6:
                    xp += 2
                    
            if gy == 3 or gy == 6:
                y += 2
                
            xx = x
            yy = 51 * gy + y
    
    def __events__(self):
        if self.debug.coords == True:
            self.root.bind("<Button-1>", self.pointer_coords)
               
    def left_click(self):
        None
        
    def right_click(self):
        None
    
    def show_cand(self, c):
        self.grid.itemconfig(c, state="normal")
        
    def hide_cand(self, c):
        self.grid.itemconfig(c, state="hidden")
    
    def generate(self):
        None
        
    def solve(self):
        None
        
    ### DEBUG ###
    def debug_(self):
        """ #######    STEP 1    ####### - Single unit, candidate population
        x = 5
        y = 4
        step = 0

        xx = x
        yy = y
        
        for _ in range(3):
            for _ in range(3):
                self.grid.create_image(xx + (10 / 2), \
                                       yy + (12 / 2), \
                                       image=self.cand_img[step])
                step += 1
                xx += 15
                
            xx = x
            yy += 15
        
        
        ###########################
        """
        
        """ #######    STEP 2    ####### - Grid population with misalignment
        x = 5
        y = 4

        xx = x
        yy = y
        
        for gy in range(1, 10):
            for gx in range(1, 10):
                # Peer population
                step = 0
                for _ in range(3):
                    for _ in range(3):
                        self.grid.create_image(xx + (10 / 2), \
                                               yy + (12 / 2), \
                                               image=self.cand_img[step])
                        print(f"gy:{gy} gx:{gx} - xx: {xx} yy: {yy} step: {step} drew: x{xx+(10/2)}y{yy+(12/2)}")
                        step += 1
                        xx += 15
                    
                    xx = 51 * (gx - 1) + x
                    yy += 15
                
                xx = 51 * gx + x
                yy = 51 * (gy - 1) + y
            
            xx = x
            yy = 51 * gy + y
        
        """
        
        #""" #######    STEP 3    #######
        x = 5
        y = 4

        xx = x
        yy = y
        
        for gy in range(1, 10):
            xp = 0
            
            for gx in range(1, 10):
                # Peer population
                step = 0
                for _ in range(3): 
                    for _ in range(3):
                        self.grid.create_image(xx + (10 / 2) + xp, \
                                               yy + (12 / 2), \
                                               image=self.cand_img[step])
                        print(f"gy:{gy} gx:{gx} - xx: {xx} yy: {yy} step: {step} drew: x{xx+(10/2)}y{yy+(12/2)}")
                        step += 1
                        xx += 15
                    
                    xx = 51 * (gx - 1) + x
                    yy += 15
                
                xx = 51 * gx + x
                yy = 51 * (gy - 1) + y
            
                if gx == 3 or gx == 6:
                    xp += 2
                    
            if gy == 3 or gy == 6:
                y += 2
                
            xx = x
            yy = 51 * gy + y
            
        #"""
        
    def pointer_coords(self):
        if self.debug.p_coords == True:
            self.root.unbind("<Button-1>")
        else:
            self.root.bind("<Button-1>", self.pointer_coords)
                
            
            
if __name__ == "__main__":
    gui = GUI()
    gui.root.mainloop()