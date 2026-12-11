#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from itertools import product
def replace_question_mark(barcode:str, pos:int, c:str)->str:
    barcode = list(barcode)
    barcode[pos] = c
    return ''.join(barcode)

def main()->None:
    """
    For a given string, find the smallest repeating pattern, knowing that:
    - a string can finished on a truncated pattern ;
    - a question mark can be any character of the alphabet
    """
    #with open("input.txt", 'r') as ftr:
    #    lines = ftr.read().splitlines()

    size_instructions = []
    alphabet = ('r', 'o', 'y', 'g', 'b', 'v')
    lines = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

    for barcode in lines:
        print(barcode)
        print(size_instructions)
        # unique characters in barcode
        barcode_letters = set(barcode)
        size = len(barcode_letters)
        
        if "?" not in barcode:
            ## special cases
            # if only one letter, then we add directly the pattern size
            if size < 2:
                size_instructions.append(size)
                continue
            # all characters are unique == no repeat: we add the size of the barcode
            if size == len(barcode):
                size_instructions.append(size)
                continue
            # only one letter duplicated
            if size == len(barcode) - 1:
                # if the last character is the first one, it's a repeat
                if barcode[0] == barcode[-1]:
                    size_instructions.append(size)
                else:
                    # else it's not: the barcode is the pattern
                    size_instructions.append(len(barcode))
                continue
            ## general case
            # the size of pattern cannot be lower than the number of unique characters
            for i in range(size, len(barcode)):
                # take pattern
                pattern = barcode[:i]
                r = len(barcode) % i
                n = len(barcode) // len(pattern)
                repeated_pattern = pattern * n
                if barcode[:-r] == repeated_pattern:
                    # then, we check if the pattern starts with the rest of the barcode
                    while r > 0:
                        # if yes, then we append the length of pattern
                        if pattern.startswith(barcode[-r:]):
                            #size_instructions.append(len(pattern))
                            break
                        # else, the whole repetition becomes the pattern, and we add the first mismatch
                        pattern = repeated_pattern + barcode[-r]
                        r = r -1
                    size_instructions.append(len(pattern))
                    break

        if "?" in barcode:
            barcode_letters.remove("?")
            size = len(barcode_letters)
            ## special cases
            if size < 2:
                # if only one letter
                size_instructions.append(1)
                continue
            # no repetition but a question mark
            if size == (len(barcode) - 1):
                # if question mark is the first or last character
                # barcode is an incomplete repetition
                if barcode[0] == "?" or barcode[-1] == "?":
                    size_instructions.append(size)
                else:
                    # else, there is no repetition, and the whole barcode is the pattern
                    size_instructions.append(len(barcode))
                continue
            if size == (len(barcode) - 2) and barcode[0] == "?" and barcode[-1] == "?":
                # if both the first AND the last character are question marks
                # barcode is an incomplete repetition
                size_instructions.append(size)
                continue

            ## general case
            l = size - 1
            not_found = True
            j = 0
            pattern = barcode[:l]
            while l < len(barcode) and j < 10:
                try:
                    assert not len(pattern) > len(barcode)
                except AssertionError:
                    print(f"This is pattern at error: {pattern}")
                    print(f"this is barcode: {barcode}")
                    raise
                j = j + 1
                pattern = pattern + barcode[l]
                #l = l + 1
                r = len(barcode) % l
                
                for i in range(l, len(barcode)):
                    if pattern == "??b?":
                        print(i)
                        print(barcode[i])
                        print(pattern)
                        print(l)
                        j += 50
                        break
                    if barcode[i] != pattern[i%l]:
                        print(pattern)
                        print(barcode)
                        print(f"i:{i}")
                        print(f"j:{j}")
                        print(f"l:{l}")
                        if barcode[i] == "?":
                            print("First")
                            j += 1
                        elif barcode[i] != "?" and pattern == '?':
                            print("Second")
                            j += 1
                            pattern = pattern[:i%l] + barcode[i] + pattern[(i%l)+1:]
                            print(f"I REACH THAT !: {barcode[i]} {pattern[i%l]}")
                            print(i)
                            print(f"Updated pattern: {pattern}")
                            try:
                                assert barcode[i] == pattern[i%l]
                            except:
                                print(f"barcode letter: {barcode[i]}")
                                print(f"pattern letter: {pattern[i%l]}")
                                raise
                        elif barcode[i] != "?" and pattern[i%l] != "?":
                            print("I REACH IT")
                            l += 1
                            break
                    else:
                        print(pattern)
                        print(barcode)
                        print(f"i:{i}")
                        print(f"j:{j}")
                        print(f"l:{l}")
                        print(f"same letters: {barcode[i]} and {pattern[(i%l)]}")
                    if i == len(barcode):
                        print("I REACHED IT !")
                        not_found = False
                if l == len(barcode):
                    break
                if j > 20:
                    break
            size_instructions.append(len(pattern))
                #not_found = True
    
    print(size_instructions)


if __name__ == '__main__':
    main()
    