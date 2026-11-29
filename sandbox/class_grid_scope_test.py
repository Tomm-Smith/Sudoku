class Sudoku:
    def __init__(self, grid):
        self.grid = grid
        #None
        
    def generate(self):
        """self.grid = [[0, 0, 0, 0, 0, 5, 0, 0, 8],
                     [0, 0, 8, 0, 6, 3, 0, 0, 0],
                     [0, 0, 7, 2, 9, 0, 0, 6, 0],
                     [0, 0, 5, 0, 8, 2, 4, 0, 6],
                     [0, 6, 0, 0, 7, 0, 5, 8, 3],
                     [0, 0, 9, 0, 0, 0, 0, 2, 0],
                     [0, 7, 2, 8, 0, 0, 0, 3, 1],
                     [0, 0, 1, 0, 0, 0, 2, 5, 4],
                     [0, 0, 3, 0, 2, 4, 8, 7, 0]]"""
        for y in range(9):
            for x in range(9):
                self.grid[y][x] = y+x

        return True
    
        print(f"Sudoku::generate(): {self.grid}")
        return self.grid

class GUI:
    def __init__(self):
        self.grid = [[0] * 9 for _ in range(9)]
        print(f"GUI:Vanilla grid:{self.grid}")

        s = Sudoku(self.grid)
        s.generate()
        print(f"GUI:Sudoku: {self.grid}")

        self.grid = [[0] * 9 for _ in range(9)]
        s.generate()
        print(f"GUI:Sudoku Post Vanilla: {self.grid}")





g = GUI()
