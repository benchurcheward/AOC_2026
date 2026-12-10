#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def replace_question_mark(barcode:str, pos:int, c:str)->str:
    barcode = list(barcode)
    barcode[pos] = c
    return ''.join(barcode)

def main()->None:

    #with open("input.txt", 'r') as ftr:
    #    lines = ftr.read().splitlines()

    instructions = []
    lines = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

    pass
if __name__ == '__main__':
    main()
    