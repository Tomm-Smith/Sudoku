
import random

class Sudoku():
    """ Completely AI generated, simply plugged in.
    """
    def __init__(self):
        None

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
        board = [[0] * 9 for _ in range(9)]
        self.fill_board(board)
        solution = [row[:] for row in board]
        
        # 2. Create a randomized list of all 81 cell coordinates
        cells = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(cells)
        
        # 3. Remove numbers while maintaining a unique solution
        cells_to_remove = 81 - max(17, min(81, clues)) # 17 is the mathematical minimum
        removed = 0
        
        for r, c in cells:
            if removed >= cells_to_remove:
                break
            backup = board[r][c]
            board[r][c] = 0
            
            # Ensure only 1 solution exists
            board_copy = [row[:] for row in board]
            if self.count_solutions(board_copy) != 1:
                board[r][c] = backup
            else:
                removed += 1
                
        return board, solution
    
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
    
    def solve_sudoku(self, board):
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    for num in range(1, 10):
                        if self.is_valid(board, row, col, num):
                            board[row][col] = num

                            if self.solve_sudoku(board):
                                return True

                            # Backtrack if the current path fails
                            board[row][col] = 0

                    return False
        return True


s = Sudoku()
print(s.generate())
