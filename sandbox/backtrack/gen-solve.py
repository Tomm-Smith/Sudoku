import random

class Sudoku():
    """ Completely AI generated, simply plugged in.
    """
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
                print(f"valid_peer(): Check row failed")
                return False
        
        # Check column
        for y_ in range(len(grid_)):
            if grid_[y_][x] == grid_[y][x] and y_ != y:
                print(f"valid_peer(): Check column failed")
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
                    print("valid_row(): Check unit failed")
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



#grid = [[0] * 9 for _ in range(9)]

grid = [
    [5, 3, 3, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

sud = Sudoku(grid)

sud.generate()
print(f"grid: {grid}")
print(sud.solve())
print(f"grid: {grid}")

