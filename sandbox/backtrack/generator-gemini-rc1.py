import random

def is_valid(board, row, col, num):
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

def fill_board(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                nums = list(range(1, 10))
                random.shuffle(nums)
                for num in nums:
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if fill_board(board):
                            return True
                        board[row][col] = 0
                return False
    return True

def count_solutions(board, limit=2):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                count = 0
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        count += count_solutions(board, limit)
                        board[row][col] = 0
                        if count >= limit:
                            return count
                return count
    return 1

def generate_sudoku(clues=35):
    # 1. Create a full valid board
    board = [[0] * 9 for _ in range(9)]
    fill_board(board)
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
        if count_solutions(board_copy) != 1:
            board[r][c] = backup
        else:
            removed += 1
            
    return board, solution

def print_board(board):
    for i, row in enumerate(board):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        row_str = ""
        for j, val in enumerate(row):
            if j % 3 == 0 and j != 0:
                row_str += "| "
            row_str += f"{val if val != 0 else '.'} "
        print(row_str)

# Example Usage
puzzle, answer = generate_sudoku(clues=32)
print("PUZZLE:")
print_board(puzzle)
