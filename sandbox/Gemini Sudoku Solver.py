def print_board(board):
    """Prints the Sudoku board in a readable grid format."""
    for i in range(len(board)):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - - -")
        for j in range(len(board[0])):
            if j % 3 == 0 and j != 0:
                print(" | ", end="")
            if j == 8:
                print(board[i][j])
            else:
                print(str(board[i][j]) + " ", end="")

def find_empty(board):
    """Finds an empty cell in the board (represented by 0).
    Returns (row, col) or None if the board is full.
    """
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 0:
                return i, j  # row, col
    return None

def is_valid(board, num, pos):
    """Checks if placing 'num' at position 'pos' (row, col) is valid
    according to Sudoku rules.
    """
    row, col = pos

    # Check the row
    for j in range(len(board[0])):
        if board[row][j] == num and col != j:
            return False

    # Check the column
    for i in range(len(board)):
        if board[i][num] == num and row != i:  # Fix a small bug if typed manually
            return False
    # Corrected column check loop:
    for i in range(len(board)):
        if board[i][col] == num and row != i:
            return False

    # Check the 3x3 box
    box_x = col // 3
    box_y = row // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True

def solve(board):
    """Solves the Sudoku board using recursive backtracking."""
    find = find_empty(board)
    if not find:
        return True  # Puzzle solved successfully
    else:
        row, col = find

    for num in range(9):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            # Backtrack step: reset cell if the choice didn't lead to a solution
            board[row][col] = 0

    return False


# Example 9x9 Sudoku Puzzle (0 represents empty squares)
example_board = [
    [7, 8, 0, 4, 0, 0, 1, 2, 0],
    [6, 0, 0, 0, 7, 5, 0, 0, 9],
    [0, 0, 0, 6, 0, 1, 0, 7, 8],
    [0, 0, 7, 0, 4, 0, 2, 6, 0],
    [0, 0, 1, 0, 5, 0, 9, 3, 0],
    [9, 0, 4, 0, 6, 0, 0, 0, 5],
    [0, 7, 0, 3, 0, 0, 0, 1, 2],
    [1, 2, 0, 0, 0, 7, 4, 0, 0],
    [0, 4, 9, 2, 0, 6, 0, 0, 7]
]

print("Original Puzzle:")
print_board(example_board)

if solve(example_board):
    print("\nSolved Puzzle:")
    print_board(example_board)
else:
    print("\nNo valid solution exists for this puzzle.")
