#!/usr/bin/env python3

"""


Notes:
- 500x500 playing area
- Detachable, attachable, and right/left click number placement options. 
- Right/Left click options would show a number drop down respectively with left
  being answers and right being notes.
  EASTER EGG: Problem 28 displays and solves on the grid when a sequence is 
  achieved in the About page.
- Solving should actively show the number changes as the algorithm works.
"""

import tkinter as tk


class GUI:
    def __init__(self):
        self.root = tk.tK()
        
        grid_x = 500
        grid_y = 500
        
        # File Menu
        
        # Canvas
        grid = tk.Canvas(root, grid_x, grid_y)
        grid.pack()
    
    def __events__(self):
        None
    
    left_click(self):
        None
        
    right_click(self):
        None
        
    generate(self):
        None
        
    solve(self):
        None
        
        
if __name__ == "__main__":
    gui = GUI()
    gui.root.mainloop()