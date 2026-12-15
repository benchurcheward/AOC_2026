#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from collections import defaultdict
import re

def find_result(lines:list[str])->None:
    """
    For a given list of strings, find and sum the sizes of the smallest repeating patterns, knowing that:
    - a string can finished on a truncated pattern ;
    - a question mark can be any character of the alphabet
    """
    result = 0
    for barcode in lines:
        # unique characters in barcode
        barcode_letters = set(barcode)
        if '?' in barcode_letters:
            barcode_letters.remove('?')
        size = len(barcode_letters)

        # ## special cases
        # # if only one letter, then we add directly the pattern size
        if size < 2:
            result += 1
            continue
        # no duplication, no repetition
        if size == len(barcode):
            result += size
            continue

        # l from size to len(barcode) +1....
        # this +1 I kept forgetting sent me to hell, as barcode[:l] won't go to l
        # I lost my mind on this... thanks to johnpeters42 for his comment
        # here: https://www.reddit.com/r/adventofcode/comments/1yckmbs/2026_day_4_part_1_python_help_needed_keep_getting/
 
        for l in range(size, len(barcode)+1):
            dico = defaultdict(set)
            found = True
            pattern = barcode[:l]
            repeated_pattern = pattern * (len(barcode)//(l) +1)
            for i in range(len(barcode)):
                # add letters from barcode and pattern
                dico[i%len(pattern)].add((barcode[i]))
                dico[i%len(pattern)].add((repeated_pattern[i]))
            for key in dico:
                # not counting question marks
                if "?" in dico[key]:
                    dico[key].remove("?")
                # if more than one letter at a position, it's mismatch
                if len(dico[key]) > 1:
                    # and we stop
                    found = False
                    break
            # if arrived here, then all position are matches
            if found == True:
                result += l
                break
    print(result)

def main()->None:

    with open("input.txt", 'r') as ftr:
        lines = ftr.read().splitlines()

    # Question 1
    find_result(lines)

    # Question2
    super_barcode = ""
    for line in lines:
        super_barcode = super_barcode + line
    lines = [super_barcode]

    find_result(lines)
    


if __name__ == '__main__':
    main()
    