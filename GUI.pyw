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


class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.config(bg="red")
        
        # +6 for unit seperation
        self.grid_x = 458 + 6
        self.grid_y = 458 + 6
        
        self.block_x = 50
        self.block_y = 50
        
        self.__gui__()
    
    def __gui__(self):
        self.__draw_grid__()
    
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
                                 fill="#ffffff")
        self.grid_bd.create_line(self.grid_x + 3, 2, \
                                 self.grid_x + 3, self.grid_y + 4, \
                                 fill="#ffffff")
        self.grid_bd.create_line(2, self.grid_y + 2, \
                                 self.grid_x + 2, self.grid_y + 2, \
                                 fill="#ffffff")
        self.grid_bd.create_line(2, self.grid_y + 3, \
                                 self.grid_x + 3, self.grid_y + 3, \
                                 fill="#ffffff")
        
        ### Draw the grid
        self.grid = tk.Canvas(self.grid_bd, width=self.grid_x, \
                              height=self.grid_y, \
                              bd=0, highlightthickness=0)
        self.grid_bd.create_window(2, 2, anchor="nw", window=self.grid)
        
        x = 0
        y = 0
        m = x
        
        for i in range(1, 9):
            m += self.block_x
            
            # Pad the units with 3 px
            if i == 3 or i == 6:
                self.grid.create_line(m - 1, y, m - 1, self.grid_y)
                self.grid.create_line(m + 1, y, m + 1 , self.grid_y)
                self.grid.create_line(x, m - 1, self.grid_x, m - 1)
                self.grid.create_line(x, m + 1, self.grid_x, m + 1)
            
            self.grid.create_line(m, y, m, self.grid_y)
            self.grid.create_line(x, m, self.grid_x, m)
            
            m += 1
    
    def __events__(self):
        None
    
    def left_click(self):
        None
        
    def right_click(self):
        None
        
    def generate(self):
        None
        
    def solve(self):
        None
        
        
if __name__ == "__main__":
    gui = GUI()
    gui.root.mainloop()