import itertools

grid = [[0,0,0,2,6,0,7,0,1], [6,8,0,0,7,0,0,9,0], [1,9,0,0,0,4,5,0,0],
        [8,2,0,1,0,0,0,4,0], [0,0,4,6,0,2,9,0,0], [0,5,0,0,0,3,0,2,8],
        [0,0,9,3,0,0,0,7,4], [0,4,0,0,5,0,0,3,6], [7,0,3,0,1,8,0,0,0]
       ]

perms = [list(itertools.permutations([i for i in range(1, 10) \
                                      if i not in grid[0]])) \
            for y in grid]
path = []

def valid_row(grid, row, sample):
    for n in range(9):
        # Rows
        if sample.count(sample[n]) > 1:
            print("Row: False")
            return False
            
        # Col
        for y in range(9):
            if n == grid[y][n] and y != row:
                print("Col: False") 
                return False

        # Unit
        xm = 0
        ym = 0
        
        if x in [1, 4, 7]:
            xm -= 1
        elif x in [2, 5, 8]:
            xm -= 2
            
        if y in [1, 4, 7]:
            ym -= 1
        elif y in [2, 5, 8]:
            ym -= 2
            
        for y_ in range(3):
            for x_ in range(3):
                if n == grid[y-ym][x-xm] \
                        and (y+ym) != y and (x+xm) != x:
                    print("Unit: False")
                    return False

    return True

def solve(grid, row=0):
    for perm in perms[row]:
        if not valid_row(grid, row, perm):
            continue

        else:
            path.append(perms[row][p_].index())

            if solve(grid, row+1):
                return True
            else:
                path.pop(-1) #end
                continue

print(f"grid: {grid}")
print(f"path: {path}")
#print(f"perms: {perms}")
#print(f"solve: {solve(grid)}")

p = list(perms[0][0])
row = [p.pop(0) if grid[0][n] == 0 else grid[0][n] for n in range(9)]
print(f"row: {row}")
print(f" valid_row(): {valid_row(grid, 0, row)}")