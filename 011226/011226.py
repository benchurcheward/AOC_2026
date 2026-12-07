#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from collections import Counter

def main()->None:
    # Question 1
    result = 1
    input_file = "input.txt"
    with open(input_file, 'r') as ftr:
        numbers = ftr.read().splitlines()
        # count and sort in descending order
        numbers = Counter(numbers).most_common()

    # Question 1
    # multiply together the 3 most common IDs
    for n in numbers[:3]:
        result = result * int(n[0])
    
    print(result)

    # Question 2
    # multiply together the 3 least common IDs
    result = 1
    for n in numbers[::-1][:3]:
        result = result * int(n[0])

    print(result)

if __name__ == '__main__':
    main()
    