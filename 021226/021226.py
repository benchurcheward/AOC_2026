#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from collections import Counter

def main()->None:
    # map the pattern with character index
    s = "roygbv"
    d = {c:s.index(c) for c in s}
    
    previous = 'r'
    distance = 0
    with open("input.txt", 'r') as ftr:
        program = ftr.read().splitlines()[0]
    
    # Question 1
    for c in list(program):
        # add indices depending on which character we visited previously
        if d[previous] < d[c]:
            distance += d[c] - d[previous]
        else:
            distance += len(s) + (d[c] - d[previous])

        # don't forget to update the previous position...
        previous = c

    print(distance)

    # Question 2
    previous = 'r'
    distance = 0
    counter_program = Counter(program)

    # maximizing transition to another character, keeping 'r' at the beginning
    s = 'rvbgyo'

    # to compute s very simply:
    # because we always begin with 'r'
    d['r'] = len(s)
    # get list of tuples (key, value), ranked by value
    l = Counter(d).most_common()
    s = ''.join([t[0] for t in l])
    # but just with logic, you could write it above...

    for c in s:
        # pass if c not in counter_program
        if c not in counter_program.keys():
            print(f"{c} not in program")
            continue
        #print(f"occurrences of {c} : {counter_program[c]}")
        # minus 1 because 1 occurrence of each letter is used for transition to next character
        distance += (counter_program[c]-1)*len(s)

        # then add transitions distances
        if d[previous] < d[c]:
            distance += d[c] - d[previous]
        else:
            distance += len(s) + (d[c] - d[previous])
        previous = c

    print(distance) 

if __name__ == '__main__':
    main()
    