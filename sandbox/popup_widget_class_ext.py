
import tkinter as tk
import math
"""

Notes:
- Use of PNG for the border backdrop to obtain a transparent border and soften
  the <Leave> event so it isn't so sharp and clunky.
- Canvas could be replaced with an image that has transparency and border using masking
  in place of drawing lines. Retrofitting should be relatively easy.
- Adjust for overlap outside of the parent canvas' drawing area and accomodate dims
  as to keep the CustomPopup inside the parent canvas. 

- Reference: https://stackoverflow.com/questions/53021603/how-to-make-a-tkinter-canvas-background-transparent

"""

class CustomPopup(tk.Canvas):
    def __init__(self, root):
        super().__init__(root)
        self.root = root
        self.selection = None
        self.cand_slct_bg = tk.PhotoImage(file="../img/cand-select.gif")

        self.root.bind("<Button-3>", lambda e : self.popup(e))

    def popup(self, e=None):
        self.selection = None
        self.pu = tk.Canvas(self.root, height=50, width=50, bg="white",\
                            bd=0, highlightthickness=0)
        self.pu.bind("<Button-1>", self.left_click)
        self.pu.bind("<Motion>", self.highlight_block)
        self.pu.bind("<Leave>", self.popup_destroy)
        
        self.root.create_window(e.x + 23, e.y + 23, window=self.pu)
        self.pu_img = self.pu.create_image(25, 25, image=self.cand_slct_bg)

    def left_click(self, e):
        nums = [[1,2,3],[4,5,6],[7,8,9]]
        
        x = math.floor(e.x / 16)
        y = math.floor(e.y / 16)
        
        print(f"x{x}y{y} r{nums[y][x]}")

        self.selection = nums[y][x]
        self.popup_destroy()
        return True
        
    def highlight_block(self, e):
        print(f"x{e.x}y{e.y}")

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


class GUI:
    def __init__(self):
        self.root = tk.Tk()

        self.cn = tk.Canvas(self.root, height=500, width=500, bg="blue")
        self.cn.pack()

        self.pu = CustomPopup(self.cn)

        self.root.bind()


if __name__ == "__main__":
    gui = GUI()
    gui.root.mainloop()
