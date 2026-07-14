
import itertools


# Source: https://sandiway.arizona.edu/sudoku/examples.html
grid = [[0,0,0,2,6,0,7,0,1], [6,8,0,0,7,0,0,9,0], [1,9,0,0,0,4,5,0,0],
        [8,2,0,1,0,0,0,4,0], [0,0,4,6,0,2,9,0,0], [0,5,0,0,0,3,0,2,8],
        [0,0,9,3,0,0,0,7,4], [0,4,0,0,5,0,0,3,6], [7,0,3,0,1,8,0,0,0]
       ]

answer = [[4,3,5,2,6,9,7,8,1], [6,8,2,5,7,1,4,9,3], [1,9,7,8,3,4,5,6,2],
          [8,2,6,1,9,5,3,4,7], [3,7,4,6,8,2,9,1,5], [9,5,1,7,4,3,6,2,8],
          [5,1,9,3,2,6,8,7,4], [2,4,8,9,5,7,1,3,6], [7,6,3,4,1,8,2,5,9]
         ]

# Bad units for testing
garbage = [[4,3,5,2,6,9,7,8,1], [6,8,2,5,7,1,4,9,3], [1,9,7,8,3,4,5,6,2],
          [8,2,6,1,9,5,3,4,7], [3,7,4,6,8,2,9,1,5], [9,5,1,7,4,3,6,2,8],
          [5,1,9,3,2,6,8,7,4], [2,4,8,9,5,7,1,3,6], [7,6,3,4,1,8,2,5,9]
         ]


def missing_row_peers(matrix_):
    """ Accumulate all the missing numbers from the rows and returns them 
    as a sudoku grid.
    """
    mpeers = []
              
    for row in matrix_:
      peers = [n for n in row if n != 0]
      #print(f"peers: {peers}")
      n = [1,2,3,4,5,6,7,8,9]
      mpeers.append([mp for mp in n if mp not in peers])
      #print(f"mpeers: {mpeers}")

    return mpeers

def show_grid(matrix_, mpeers_, answer_):
    """ Pretty display"""
    print("grid:                        mpeers:            answer:")
    print("+-------+-------+-------+", end="")
    print("                       +-------+-------+-------+")
    
    for y in range(len(matrix_)):
        print("| ", end="")
        
        for x in range(len(matrix_)):
            # matrix_
            print(f"{matrix_[y][x]} ", end="")
            if x == 2 or x == 5:
                print("| ", end="")
            if x == 8:
                print("|", end="")
                
        # mpeers
        print("   ", end="")
        for mp in mpeers_[y]:
            print(f" {mp}", end="")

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
            print("+-------+-------+-------+", end="")
            print("                       +-------+-------+-------+")
    print("+-------+-------+-------+", end="")
    print("                       +-------+-------+-------+")

    return True

def valid_peer(peer, v_row, v_col):
    """Check if peer is acceptable in row, column, and box; return boolean.
    
        - throw False if a valid number is in v_row, v_col
    """
    # return false if number exists in location
    #if grid[v_row][v_col] != 0:
    #    print("A")
    #    return False
        
    # Check row
    for x in grid[v_row]:
        if x == peer:
            print("B")
            return False
    
    # check column
    for y in range(9):
        if grid[y][v_col] == peer:
            print("C")
            return False
    
    # check box
    x_,y_ = None, None
    
    if v_row >= 0 and v_row <= 2:
        y_ = 0
    elif v_row >= 3 and v_row <= 5:
        y_ = 3
    elif v_row >= 6 and v_row <= 8:
        y_ = 6
    else:
        print("I DON'T KNOW!!!!!! - A723903")
        
    if v_col >= 0 and v_col <= 2:
        x_ = 0
    elif v_col >= 3 and v_col <= 5:
        x_ = 3
    elif v_col >= 6 and v_col <= 8:
        x_ = 6
    else:
        print("idk, afk - D90382487")
        
        
    for y in range(y_, y_+2):
        for x in range(x_, x_+2):
            if y == v_row and x == v_col:
                continue
            
            if grid[y][x] == peer:
                print("D")
                return False
                
    return True


mpeers = missing_row_peers(grid)
perms = [list(itertools.permutations(mpeers[y])) for y in range(len(mpeers))]

show_grid(grid, mpeers, answer)
print(f"mpeers: {mpeers}\n\n")

# Print entire permutations path list
if 0:
    for y in range(len(perms)):
        print(f"----row {y+1}-----------------------------------------------------")
        print(perms[y])


""" Backtracking

step = [r1, r2, r3, ...]

# step(grid, )
def step(matrix_, perms_, y, stone):
    
    # Step through the rows of the permutations grid
    for row in range(len(perms_)):
        
"""