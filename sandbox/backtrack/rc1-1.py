
import itertools
debug = True

# Source: https://sandiway.arizona.edu/sudoku/examples.html
grid = [[0,0,0,2,6,0,7,0,1], [6,8,0,0,7,0,0,9,0], [1,9,0,0,0,4,5,0,0],
        [8,2,0,1,0,0,0,4,0], [2,0,4,6,0,2,9,0,0], [0,5,0,0,0,3,0,2,8],
        [0,0,9,3,0,0,0,7,4], [0,4,0,0,5,0,0,3,6], [7,0,3,0,1,8,0,0,0]
       ]

answer = [[4,3,5,2,6,9,7,8,1], [6,8,2,5,7,1,4,9,3], [1,9,7,8,3,4,5,6,2],
          [8,2,6,1,9,5,3,4,7], [3,7,4,6,8,2,9,1,5], [9,5,1,7,4,3,6,2,8],
          [5,1,9,3,2,6,8,7,4], [2,4,8,9,5,7,1,3,6], [7,6,3,4,1,8,2,5,9]
         ]

# Bad units for testing
garbage = [[1,2,3,4,5,6,7,8,9], 
           [6,8,2,5,7,1,4,9,3], 
           [1,9,7,8,3,4,5,6,2],
           [8,2,6,1,9,5,3,4,7], 
           [3,8,4,6,8,2,3,1,5], 
           [9,5,1,7,4,3,6,2,8],
           [5,1,9,3,2,6,8,7,4], 
           [2,4,8,9,5,7,1,3,6], 
           [7,6,3,4,1,8,2,5,9]
         ]

perms = [list(itertools.permutations([i for i in range(1, 10) \
                                      if i not in grid[0]])) \
            for y in grid]
path = []
ptr = answer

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
        #if row.count(row[x]) > 1:
        #    print("Row: False")
        #    return False
            
        # Col
        #for y_ in range(9):
        #    if row[x] == grid[y_][x] and y_ != y:
        #        print(f"Col: False y{y_} x{x}") 
        #        return False

        # Unit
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
        
        
        for uy in range(3):
            for ux in range(3):
                # BUG needing squooshed
                try:
                    print(f"x{x}y{y} xo:{xo} x-xo:{x-xo} yo: {yo} y-yo:{y-yo} grid[{y}][{x}]:{grid_[y][x]}", end=' ')
                    print(f"| if grid_[{y-yo}][{x-xo}] == grid_[{y}][{x}] and (x-xo: {x-xo}) != x{x} and (y-yo: {y-yo} != y{y}")
                    if grid_[y-yo][x-xo] == grid_[y][x] and (x - xo) != x and \
                            (y - yo) != y:
                        return False
                except IndexError:
                    if debug: print("valid_row: Unit loop, index overstep.")
            
            
        # for y_ in range(3):
            # for x_ in range(3):
                # if grid[y_][x_] == grid[y-yo][x-xo] \
                        # and (y+yo) != y and (x+xo) != x:
                    # print("Unit: False")
                    # return False

    return True
    
show_grid(ptr, answer)

r = 4

p = list(perms[0][0])
row = [p.pop(0) if ptr[r][n] == 0 else ptr[r][n] for n in range(9)]
#row = [2, 3, 9, 3, 2, 6, 2, 3, 5]
print(f"row: {row}")
print(f" valid_row(): {valid_row(ptr, row, r)}")