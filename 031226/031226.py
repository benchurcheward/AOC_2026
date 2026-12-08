#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from itertools import combinations
from collections import defaultdict

def find_all(s, c):
    idx = s.find(c)
    while idx != -1:
        yield idx
        idx = s.find(c, idx + 1)

def main()->None:
    # Find squares corners as '#' in lines
    # idea: store corners positions in dictionary (?)
    # or with list of lists/tuples
    # the compare positions and distance between two corners
    # and the line number
    # will it work ? let's see !

    # first, load the data
    with open("input.txt", 'r') as ftr:
        lines = ftr.read().splitlines()

    #lines = "#######\n#######\n#######\n#######\n#######\n#######\n#######"
    #lines = "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#.."
    #lines = lines.split('\n')
    # O(1) request time for set
    squares = defaultdict(set)
    r_squares = {}

    for index, line in enumerate(lines):
        positions = [i for i, c in enumerate(line) if c == "#"]
        r_squares[index] = set(positions)
        for corner in combinations(positions, 2):
            squares[index].add(corner)

    square_numbers = 0
    max_index = index
    # list() avoid RunTimeError exception: dicionary changed size
    # which is completely irrelevant: no operations is made on squares dictionary at this point
    for i in list(squares.keys()):

        for corner in squares[i]:
            # check if same corner occurs at a line
            # with same distance index as distance between corners positions
            if corner in squares[i + (corner[1] - corner[0])]:
                square_numbers += 1
    
    print(f"This is the number of squares: {square_numbers}")

    # Question 2

    # trickier, getting the corners as tuples may impede me for this question...(?)
    # I add above r_squares object in which I store positions

    rotating_squares_number = 0

    #all_positions.sort()
    #left_corners = defaultdict(list)
    
    # for each line number
    for index in list(r_squares.keys()):
        # for each hashtag position in line index
        for i in r_squares[index]:
            #print(f"This is actual position: {(index, i)}")
            # for each position smaller than i
            for left_i in range(i):
                # compute difference
                width_left = i - left_i
                #print(f"This is left_i: {left_i}")
                #for each position greater than i
                for right_i in range(i + 1, len(line)):
                    #print(f"This is right_i: {right_i}")
                    # computer difference
                    width_right = right_i - i
                    # looking for squares:
                    # index on the left is equal to index
                    # + difference on the right
                    left_index = index + width_right
                    # index on the right is equal to index
                    # + difference on the left
                    right_index = index + width_left
                    full_width = width_left + width_right
                    bottom_index = index + full_width
                    bottom_i = i + (width_right - width_left)
                    if left_index < 0:
                        continue
                    if not right_index < len(line):
                        continue
                    if bottom_index > max_index:
                        continue
                    if left_i in r_squares[left_index] and right_i in r_squares[right_index] and bottom_i in r_squares[bottom_index]:
                        rotating_squares_number += 1
                    #print((index, i), (left_index, left_i), (right_index, right_i), (bottom_index, bottom_i))

                        
                    #print(new_i, new_j)
    #print("This is the dict left_corners:", left_corners)
    print("This is the dict r_squares:", r_squares)
    print(f"This is the number of rotating squares: {rotating_squares_number}")
    print(f"Thi is the total number of squares: {square_numbers + rotating_squares_number}")
    print(max_index)

    ## Still not the right answer, I don't understand what is not computing correctly now...........
    
if __name__ == '__main__':
    main()
    