"""
Problem Statement

You are given a string string and an integer max_width.

Your task is to wrap the string into a paragraph of width max_width.

Function Description

Complete the wrap function in the editor below.

The wrap function has the following parameters:

string: A long string.

max_width: An integer representing the maximum width of each line.

Returns

A single string with newline characters (\n) where the line breaks should appear.

Input Format

The first line contains a string string.

The second line contains the width max_width.

Constraints

The string contains only English alphabetic letters.

The width is a positive integer.

Sample Input

ABCDEFGHIJKLIMNOQRSTUVWXYZ
4

Sample Output

ABCD
EFGH
IJKL
IMNO
QRST
UVWX
YZ
"""

import textwrap

def wrap(string, max_width): 
    return textwrap.fill(string,max_width)
    
if __name__ == '__main__':
    string, max_width = input(), int(input())
    result = wrap(string, max_width)
    print(result)
