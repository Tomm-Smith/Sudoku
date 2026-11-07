
import itertools
debug = True

# Source: https://sandiway.arizona.edu/sudoku/examples.html
grid = [[4,0,0,0,0,0,8,0,5], # 0
        [0,3,0,0,0,0,0,0,0], # 1
        [0,0,0,7,0,0,0,0,0], # 2
        [0,2,0,0,0,0,0,6,0], # 3
        [0,0,0,0,8,0,4,0,0], # 4
        [0,0,0,0,1,0,0,0,0], # 5
        [0,0,0,6,0,3,0,7,0], # 6
        [5,0,0,2,0,0,0,0,0], # 7
        [1,0,4,0,0,0,0,0,0]] # 8

answer = [[4,1,7,3,6,9,8,2,5], # 0
          [6,3,2,1,5,8,9,4,7], # 1
          [9,5,8,7,2,4,3,1,6], # 2
          [8,2,5,4,3,7,1,6,9], # 3
          [7,9,1,5,8,6,4,3,2], # 4
          [3,4,6,9,1,2,7,5,8], # 5
          [2,8,9,6,4,3,5,7,1], # 6
          [5,7,3,2,9,1,6,8,4], # 7
          [1,6,4,8,7,5,2,9,3]] # 8

# Bad units for testing
garbage = [[4,3,5,2,6,9,7,8,1], 
           [6,8,2,5,7,1,4,9,3], 
           [1,9,7,8,3,4,5,6,2],
           
           [8,2,6,1,9,5,3,4,7], 
           [3,7,4,6,8,2,9,1,5], 
           [9,5,1,7,4,3,6,2,8],
           
           [5,1,9,3,2,6,8,7,4], 
           [2,4,8,9,5,7,1,3,6], 
           [7,6,3,4,1,8,2,4,9]
         ]

# Permutation list of values NOT in grid rows
perms = [list(itertools.permutations([i for i in range(1, 10) \
                                      if i not in grid[0]])) \
            for y in grid]
path = []

def show_grid(matrix_, answer_):
    """ Pretty display"""
    print("grid:                        mpeers:            answer:")
    print("    0 1 2   3 4 5   6 7 8")
    print("  +-------+-------+-------+", end="")
    print("          +-------+-------+-------+")
    
    for y in range(len(matrix_)):
        print(f"{y} | ", end="")
        
        for x in range(len(matrix_)):
            # matrix_
            #print(f"{matrix_[y][x]} ", end="")
            if matrix_[y][x] == 0:
                print(". ", end="")
            else:
                print(f"{matrix_[y][x]} ", end="")
                
            if x == 2 or x == 5:
                print("| ", end="")
            if x == 8:
                print("|", end="")

        # answers
        print("          | ", end="")
        for x in range(len(answer_)):
            print(f"{answer[y][x]} ", end="")
            if x == 2 or x == 5:
                print("| ", end="")
            if x == 8:
                print("|", end="")
        print()
        
        # matrix_
        if y == 2 or y == 5:
            print("  +-------+-------+-------+", end="")
            print("          +-------+-------+-------+")
    print("  +-------+-------+-------+", end="")
    print("          +-------+-------+-------+")

    return True

def valid_peer(grid_, x, y):
    """Strictly verify that the peer at xy coordinates is valid in row, column, 
    and unit."""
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

def valid_row(grid, row, y):
    """Check that all peers in the provided row are valid (No duplicates) 
    against row, column, and unit peers, considering row is different from grid.
    
        - grid - Vanilla grid 
        - row  - list of row values to be checked
        - y    - the y coordinate of row being checked"""
    grid_ = grid
    grid_[y] = row
    
    for x in range(len(row)):
        if not valid_peer(grid_, x, y):
            return False

    return True
    
def solve(grid_, perms_, row):
    for perm in perms_[row]:
        if not valid_row(grid_[:], row, perm):
            continue

        else:
            path.append(perms_[row][p_].index())

            if solve(grid_, row+1):
                return True
            else:
                path.pop(-1) #end
                continue


show_grid(grid, answer)

r = 6

p = list(perms[0][0])
row = [p.pop(0) if ptr[r][n] == 0 else ptr[r][n] for n in range(9)]
#row = [0, 0, 0, 2, 6, 0, 7, 0, 1]
print(f"row: {row}")
