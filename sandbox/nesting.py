

matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]
         ]

"""
1               # Step 1
    4           # Step 2
    5
        7 8 9
    6
        7 8 9
2
    4
        7 8 9
    5
        7 8 9
    6
        7 8 9
3
    4
        7 8 9
    5
        7 8 9
    6
        7 8 9
"""

path = [0, 0, 0]
r = 0
c = 0
max = 3

def control_logic(nest, matrix_, r, c, max):
    """Control logic example"""

    if nest > max - 1:
        print("ERROR: Max nests exceeded")
        return False

    for col in range(len(matrix_[r])):
        control_logic(nest+1, matrix_, r+1, c+1, max)
        
        if nest == max - 1:
            for r in range(len(matrix_[r])):
                print(f"r ")
            
        
    """ 
    for col in range(len(matrix_[r])):
        print(f"nest:{nest}  r:{r}  c:{c}  matrix_[r][c]:{matrix_[r][c]}")
        
        if nest == max - 1:
            for col in range(len(matrix_[r])):
                print(f"col: {col}  ", end="")
            print()
            
            return True
        else:
            ret = control_logic(nest+1, matrix_, r+1, c, max)
            if not ret:
                return False
    """
    
    """ 
    for col in range(len(matrix_[nest])):
        print(col)
        
    print(f"Parent 1 : nest: {nest}")
    control_logic(nest+1, matrix_)
    print(f"Parent 2 : nest: {nest}")
    """
    
    return True 


control_logic(0, matrix, r, c, max)