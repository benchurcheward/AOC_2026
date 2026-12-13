#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from collections import defaultdict
import math

def main()->None:
    with open("input.txt", 'r') as ftr:
        lines = ftr.read().splitlines()

    #lines = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"
    #lines = lines.split('\n')

    grid = defaultdict(set)

    for line in lines:
        origin, destinations = line.split('-')
        destinations = destinations.split(',')
        for dest in destinations:
            grid[origin].add(dest)
            grid[dest].add(origin)
    
    connectivity_max = 0
    for key in grid:
        l = len(grid[key])
        if l > connectivity_max:
            connectivity_max = l

    # the grid is supposed to be a square
    corners = [key for key in grid if len(grid[key]) == 2]
    exterior_edges = set([key for key in grid if len(grid[key]) == 3])
    origin = corners[0]
    path_to_corner = [origin]

    print(grid[origin])
    i = 0
    while True:
        i += 1
        for dest in grid[origin]:
            print(dest)
            print(len(grid[dest]))
            print(grid[dest])
            if dest not in exterior_edges:
                continue
            if dest in path_to_corner:
                continue
            path_to_corner.append(dest)
            if dest in corners:
                print(f'get the corner:{dest}')
                break
        origin = dest
        if i > 41:
                break

    print(path_to_corner)
    print(l)
    print(len(grid))
    print(len([key for key in grid if len(grid[key]) == 2]))
    print(len([key for key in grid if len(grid[key]) == 3]))
    print(len([key for key in grid if len(grid[key]) == connectivity_max]))

if __name__ == '__main__':
    main()
    