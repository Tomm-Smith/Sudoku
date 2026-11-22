class Sudoku:
    def __init__(self, grid):
        #self.grid = grid
        None
        
    def generate(self):
        self.grid = [[0, 0, 0, 0, 0, 5, 0, 0, 8],
                     [0, 0, 8, 0, 6, 3, 0, 0, 0],
                     [0, 0, 7, 2, 9, 0, 0, 6, 0],
                     [0, 0, 5, 0, 8, 2, 4, 0, 6],
                     [0, 6, 0, 0, 7, 0, 5, 8, 3],
                     [0, 0, 9, 0, 0, 0, 0, 2, 0],
                     [0, 7, 2, 8, 0, 0, 0, 3, 1],
                     [0, 0, 1, 0, 0, 0, 2, 5, 4],
                     [0, 0, 3, 0, 2, 4, 8, 7, 0]]
        return self.grid

class GUI:
    grid = [[0] * 9 for _ in range(9)]
    
    def __init__(self):
        print(f"GUI:self.grid:{self.grid}")
        s = Sudoku(self.grid)
        r = s.generate()
        print(f"GUI:self.grid{self.grid}")
        print(f"Sudoku:self.grid:{s.grid}")
        print(f"s.generate():{r}")




g = GUI()
