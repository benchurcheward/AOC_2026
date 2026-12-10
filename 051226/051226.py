#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from itertools import product
from math import floor

def limit_result(n1:int, n2:int, threshold=9999)->int:
    """
    If n1 above threshold, return n2.
    For question 2.
    """
    if n1 > threshold:
        return n2
    return n1

def do_operation(operation:str, n:int)->int:
    """
    Parse instructions and compute operations.
    """
    if operation.isdigit():
        return limit_result((n*10 + int(operation)), n)
    if n == 0:
        if operation[0] == '0' and operation[1] == '-':
            return int(operation[3])
        else:
            return 0
    elif operation[1] == '-':
        return int(str(n).replace(operation[0], operation[3]))
    elif operation.startswith('*'):
        return limit_result((n * int(operation[1])), n)
    elif operation.startswith('/'):
        return floor(n / int(operation[1]))
    elif operation[0] == "b":
        return floor(n / 10)
    elif operation == 'oct':
        return limit_result(int(''.join([c for c in oct(n) if c.isdigit()])), n)

def main()->None:
    with open('input.txt', 'r') as ftr:
        # there is only one line of possible instructions
        instructions = ftr.read().splitlines()[0]
    
    # turn instructions into a list
    instructions = instructions.replace('[', '')
    instructions = instructions.replace(']', '')
    instructions = instructions.split(' ')
    print(instructions)
    
    # only those operations have an effect on 0
    instructions_changing_zero = set([c for c in instructions if c.startswith('0-') or c.isdigit()])

    # possible outputs
    numbers = set()

    # Question 1
    # first perform relevant instructions
    for op in instructions_changing_zero:
        n = 0
        n = do_operation(op, n)
        numbers.add(n)
        list_numbers = list(numbers)
    # at most three instructions
    # not range(1, n+1) because we already made a first round of operations
    for i in range(1, 3):
        for operations in product(instructions, repeat=i):
            for n in list_numbers:
                for op in operations:
                    n = do_operation(op, n)
                numbers.add(n)
    
    sum_numbers = sum(numbers)
    print(sum_numbers)

    ##NOTE: this is NOT the most efficient method !
    # the answer in Question 2 is significantly faster
    # above we test all the combinations: it is NOT efficient
    # notably if i gets big: if i = 9 or 10, the program runs for long minutes...
    # but, for small values of i (like, 3) the answer above is quick enough
    
    # Question 2

    # out of curiosity, to see how much buttons we push
    i = 3 # we have already pushed 3 buttons in Question 1

    # we don't want to check ALL operations
    # as we don't know when to stop
    # this is way faster
    new_sum_numbers = sum(numbers)
    while True:
        list_numbers = list(numbers)
        i += 1
        sum_numbers = new_sum_numbers
        for op in instructions:
            for n in list_numbers:
                n = do_operation(op,n)
                numbers.add(n)

        new_sum_numbers = sum(numbers)
        # did the sum change ? if no, no numbers have been added
        # so we stop
        if new_sum_numbers == sum_numbers:
            break 
    print(new_sum_numbers, i)
    ##NOTE: we obtain i = 12 in just a fraction of second
    # (look above for the speed of the code for question 1 with i above 10)
    # I kept both answers, to get alternatives
    # but the answer of question 2 should be adapted
    # and be kept as the only answer of the whole problem
        
    pass

if __name__ == '__main__':
    main()
    