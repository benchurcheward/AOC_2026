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

    lines = "#######\n#######\n#######\n#######\n#######\n#######\n#######"
    lines = "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#.."
    lines = lines.split('\n')
    # O(1) request time for set
    squares = defaultdict(set)
    r_squares = {}
    all_positions = set()

    for index, line in enumerate(lines):
        positions = [i for i, c in enumerate(line) if c == "#"]
        try:
            assert not index < 0
        except AssertionError:
            print(index)
            print(line)
            print(lines.index(line))
            raise
        all_positions = all_positions | set(positions)
        r_squares[index] = positions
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
    
    print(square_numbers)

    # Question 2

    # trickier, getting the corners as tuples may impede me for this question...(?)
    # I add above r_squares object in which I store positions

    rotating_squares_number = 0

    all_positions = list(all_positions)
    all_positions.sort()
    left_corners = defaultdict(list)

    for p in all_positions:
        try:
            assert not p < 0
        except AssertionError:
            print(p)
            print(all_positions)
            print(all_positions.index(p))
            raise

        for corner in list(r_squares.keys()):
            try:
                assert not corner < 0
            except:
                raise

            if p in r_squares[corner]:
                left_corners[p].append(corner)
            
    for p in list(left_corners.keys()):
        for i in left_corners[p]:
            for q in range(p+1, max_index):
                #print("CONNARD")
                for j in left_corners[q]:
                    if  (j == i):
                        continue
                    ecart = j - i
                    new_i = i - ecart//2
                    new_j = j - ecart//2
                    new_p = p + ecart
                    new_q = q + ecart
                    if new_i < 0 or new_j < 0 or new_p < 0 or new_q < 0:
                        continue
                    if new_i in left_corners[new_p] and new_j in left_corners[new_q]:
                        rotating_squares_number += 1
                        print((i, p) ,(j, q), (new_i, p+(j-i)), (new_j, q+(j-i)))
                    #print(new_i, new_j)
    
    print(left_corners)
    print(rotating_squares_number)
    print(square_numbers + rotating_squares_number)
if __name__ == '__main__':
    main()
    