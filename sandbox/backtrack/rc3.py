
import itertools
debug = True

# Source: https://sandiway.arizona.edu/sudoku/examples.html
grid = [[0,0,0,2,6,0,7,0,1], [6,8,0,0,7,0,0,9,0], [1,9,0,0,0,4,5,0,0],
        [8,2,0,1,0,0,0,4,0], [2,0,4,6,0,2,9,0,0], [0,5,0,0,0,3,0,2,8],
        [0,0,9,3,0,0,0,7,4], [0,4,0,0,5,0,0,3,6], [7,0,3,0,1,8,0,0,0]
       ]

answer = [[4,3,5,2,6,9,7,8,1], 
          [6,8,2,5,7,1,4,9,3], 
          [1,9,7,8,3,4,5,6,2],
          
          [8,2,6,1,9,5,3,4,7], 
          [3,7,4,6,8,2,9,1,5], 
          [9,5,1,7,4,3,6,2,8],
          
          [5,1,9,3,2,6,8,7,4], 
          [2,4,8,9,5,7,1,3,6], 
          [7,6,3,4,1,8,2,5,9]
         ]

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

perms = [list(itertools.permutations([i for i in range(1, 10) \
                                      if i not in grid[0]])) \
            for y in grid]
path = []
ptr = grid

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

def valid_row(grid_, row, y):
    for x in range(9):
        # Rows
        if row.count(row[x]) > 1:
           print("Row: False")
           return False
            
        # Col
        for y_ in range(9):
           if row[x] == grid[y_][x] and y_ != y:
               print(f"Col: False y{y_} x{x}") 
               return False

        """ Unit - Offset peer position in unit, adjust to unit 0,0 and iterate
            the unit yx 0-3 comparing duplicates."""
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
                #print(f"y{y}x{x} uy{uy}ux{ux} yo{yo}xo{xo} ")
                if y == uy and x == ux:
                    continue
                
                if grid_[y][x]  == grid_[uy][ux]:
                    #print("return False")
                    return False

    return True

def solve(grid_, perms_, row):
    for perm in perms_[row]:
        if not valid_row(grid_, row, perm):
            continue

        else:
            path.append(perms_[row][p_].index())

            if solve(grid_, row+1):
                return True
            else:
                path.pop(-1) #end
                continue


show_grid(ptr, answer)

r = 6

p = list(perms[0][0])
row = [p.pop(0) if ptr[r][n] == 0 else ptr[r][n] for n in range(9)]
#row = [2, 3, 9, 3, 2, 6, 2, 3, 5]
print(f"row: {row}")
print(f" valid_row(): {valid_row(ptr, row, r)}")