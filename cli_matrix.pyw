#!/usr/bin/env python


"""

"""

import random


class Generator:
    def __init__(self):
        self.matrix = [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0],
                       [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0],
                       [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]
                      ]
        
    def populate_matrix(self):
        """Populate the matrix with random numbers that only harmonize on the 
        X axis.
        """
        
        for y in range(9):
            nums = [i for i in range(1, 10)]
            
            for x in range(9):
                n = nums.pop(random.randint(0, len(nums)-1))
                self.matrix[y][x] = n
                
                
    def offset_cascade(self):
        """Populate the matrix using the Offset Cascade method of calculating
        3 axis harmony via a fixed routine. 
        
        METHOD:
          - Starting from the farthest top, left corner populate a 1 and repeat
            throughout all other grid areas, offsetting location with a cascade 
            effect as to keep unique X, Y, grid harmonies.
              - Rules:
                - Natural movement is down-right bias
                - If down/right cannot be appeased it wraps left-right with top
                  rollover. EG. bottom filled, then first acceptable top-left, 
                  moving right and down where not acceptable.
                +-------+-------+-------+
                | 1 2 3 | 0 0 0 | 0 0 0 |
                | 0 0 0 | 1 2 3 | 0 0 0 |
                | 0 0 0 | 0 0 0 | 1 2 3 |
                +-------+-------+-------+
                | 3 1 2 | 0 0 0 | 0 0 0 |
                | 0 0 0 | 3 1 2 | 0 0 0 |
                | 0 0 0 | 0 0 0 | 3 1 2 |
                +-------+-------+-------+
                | 2 3 1 | 0 0 0 | 0 0 0 |
                | 0 0 0 | 2 3 1 | 0 0 0 |
                | 0 0 0 | 0 0 0 | 2 3 1 |
                +-------+-------+-------+
                
                +-------+-------+-------+
                | 1 2 3 | 0 0 0 | 4 5 6 |
                | 4 5 6 | 1 2 3 | 0 0 0 |
                | 0 0 0 | 4 5 6 | 1 2 3 |
                +-------+-------+-------+
                | 3 1 2 | 0 0 0 | 6 4 5 |
                | 6 4 5 | 3 1 2 | 0 0 0 |
                | 0 0 0 | 6 4 5 | 3 1 2 |
                +-------+-------+-------+
                | 2 3 1 | 0 0 0 | 5 6 4 |
                | 5 6 4 | 2 3 1 | 0 0 0 |
                | 0 0 0 | 5 6 4 | 2 3 1 |
                +-------+-------+-------+
                
                +-------+-------+-------+
                | 1 2 3 | 0 0 0 | 4 5 6 |
                | 4 5 6 | 1 2 3 | 0 0 0 |
                | 0 0 0 | 4 5 6 | 1 2 3 |
                +-------+-------+-------+
                | 3 1 2 | 0 0 0 | 6 4 5 |
                | 6 4 5 | 3 1 2 | 0 0 0 |
                | 0 0 0 | 6 4 5 | 3 1 2 |
                +-------+-------+-------+
                | 2 3 1 | 0 0 0 | 5 6 4 |
                | 5 6 4 | 2 3 1 | 0 0 0 |
                | 0 0 0 | 5 6 4 | 2 3 1 |
                +-------+-------+-------+
          - 
        """
        
        self.vanilla_matrix = [[1,2,3,7,8,9,4,5,6], [4,5,6,1,2,3,7,8,9], [7,8,9,4,5,6,1,2,3],
                               [3,1,2,9,7,8,6,4,5], [6,4,5,3,1,2,9,7,8], [9,7,8,6,4,5,3,1,2],
                               [2,3,1,8,9,7,5,6,4], [5,6,4,2,3,1,8,9,7], [8,9,7,6,5,4,2,3,1]
                              ]

        


    def print_matrix(self, matrix):
        """Considering a multidimmensional matrix as grid, display the matrix
        in a human readable fashion
        
        +-------+-------+-------+
        | 9 2 1 | 9 2 1 | 9 2 1 |
        | 8 3 4 | 8 3 4 | 8 3 4 |
        | 7 6 5 | 7 6 5 | 7 6 5 |
        +-------+-------+-------+
        | 9 2 1 | 9 2 1 | 9 2 1 |
        | 8 3 4 | 8 3 4 | 8 3 4 |
        | 7 6 5 | 7 6 5 | 7 6 5 |
        +-------+-------+-------+
        | 9 2 1 | 9 2 1 | 9 2 1 |
        | 8 3 4 | 8 3 4 | 8 3 4 |
        | 7 6 5 | 7 6 5 | 7 6 5 |
        +-------+-------+-------+
        """
        
        print("+-------+-------+-------+")
        
        
        for y in range(len(matrix)):
            print("| ", end="")
            
            for x in range(len(matrix[y])):
                print(f"{matrix[y][x]} ", end="")
                
                if x == 2 or x == 5:
                    print("| ", end="")
                
                if x == 8:
                    print("|")
                    
                    
            if y == 2 or y == 5:
                print("+-------+-------+-------+")
            
        print("+-------+-------+-------+")


if __name__ == "__main__":
    g = Generator()

    #g.print_matrix(g.matrix)

    #print("Generator::__init__: Vanilla Matrix:")
    #g.print_matrix(g.vanilla_matrix)
    
    print("\nGenerator::populate_matrix:")
    g.populate_matrix()
    g.print_matrix(g.matrix)