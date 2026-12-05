import sys

def find_num_square_grids(forest_file):

    """
     Turns 
     #...#
     .....
     .....
     #...#

     to

     ['#', '.', '.', '.', '#'] , ['.', '.', '.', '.', '.'] , ['.', '.', '.', '.', '.'] , ['#', '.', '.', '.', '#']
    """
    forest = list(open(forest_file, 'r'))

    # Strip out newlines
    forest = list(map(lambda line: line.strip(), forest))

    for line in forest:
        for place in line:
            print(place, end=" ")
        print("\n")


    num_squares = 0

    """
    First need to check the largest possible square, the size of the grid, use square_size as length and width
    After checking all possibilities, subtrack one from square_size and continue iterating until square_size is 2.
    When square size is smaller than the total forest grid, move left to right, while x + square_size <= forest_length
        Travel down one length and repeate (n^2)
    Everytime we find a square, increment num_squares
    # Start at the grid (0,0), i.e. forest[0][0], 

    # forest:
     ['#', '.', '.', '.', '#'] , ['.', '.', '.', '.', '.'] , ['.', '.', '.', '.', '.'] , ['#', '.', '.', '.', '#']

    i.e.


     ['#', '.', '.', '.', '#']
     ['.', '.', '.', '.', '.']
     ['.', '.', '.', '.', '.']
     ['#', '.', '.', '.', '#']

    """

    square_size = len(forest)

    #print(f"Forest length: {len(forest)}")
    # start off with square_size of 5
    while square_size >= 2:

        
        #print(f"Checking square size of {square_size}")
        #print(f"i: {range(len(forest) - square_size)}")
        #print(f"j: {range(len(forest) - square_size)}")
        for i in range(len(forest) - square_size + 1):
            for j in range(len(forest) - square_size + 1):
                #print(f" [{i}, {j}] , [{i},{j+square_size-1}], [{i+square_size-1},{j}], [{i+square_size-1},{j+square_size-1}] ]")
                #print(forest[i][j] + "," + forest[i][j+square_size-1] + "," + forest[i+square_size-1][j] + "," + forest[i+square_size-1][j+square_size-1])
                if (forest[i][j] == '#'
                    and forest[i][j+square_size-1] == '#'
                    and forest[i+square_size-1][j] == '#'
                    and forest[i+square_size-1][j+square_size-1] == "#"):
                    #print("Found a square!")
                    num_squares += 1
                #print(forest[i][j], end="")
           # print("\n")

        #print("----------------")

        # check a smaller square
        square_size -= 1
 

    return num_squares


def main():
    if len(sys.argv) != 2:
        print("Usage: day_03_foggy_forest.py forest_file")
        return -1

    num_squares = find_num_square_grids(sys.argv[1])
    print(f"Number of squares found in forest: {num_squares}")

if __name__ == "__main__":
    main()
