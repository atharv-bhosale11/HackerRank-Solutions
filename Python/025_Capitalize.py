"""
Problem Statement
You are given a full name consisting of alphanumeric characters and spaces.

Your task is to capitalize the first character of each word in the given string.

Important: Only the first character of each word should be capitalized. The remaining characters must remain unchanged.

For example:
- chris → Chris
- alan → Alan
- 12abc → 12abc
Input Format
A single line of input containing the full name, s.
Constraints
- The string consists of alphanumeric characters and spaces.
Output Format
Print the capitalized string.
Sample Input
chris alan

Sample Output
Chris Alan
"""

#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the solve function below.
def solve(s):
    words = s.split(" ")
    result = []
    
    for word in words:
        if word != "":
            result.append(word[0].upper() + word[1:])
        else:
            result.append("")
    
    return " ".join(result)
                
            
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = solve(s)

    fptr.write(result + '\n')

    fptr.close()
