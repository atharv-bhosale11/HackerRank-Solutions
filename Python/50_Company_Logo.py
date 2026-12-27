"""
Problem Statement
A newly opened multinational company wants to design its logo using the three most frequently occurring characters in its company name.

You are given a string s containing lowercase English letters. Your task is to find the three most common characters in the string.

Follow these conditions:
1. Print the three most common characters along with their occurrence counts.
2. Sort the characters in descending order of their occurrence count.
3. If two or more characters have the same occurrence count, sort them alphabetically.
Input Format
A single line containing a string s, representing the company name.
Constraints
- The string contains only lowercase English letters (a–`z`).
- The string has at least three distinct characters.
Output Format 
Print the three most common characters and their occurrence counts, each on a separate line.
- Sort by occurrence count in descending order.
- If occurrence counts are equal, sort characters alphabetically.
Sample Input 0
aabbbccde

Sample Output 0
b 3
a 2
c 2
"""

#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter

if __name__ == '__main__':
    s = input()
    
    count = Counter(s)
    
    result = sorted(count.items(),key = lambda x:(-x[1],x[0]))
    
    for char,freq in result[:3]:
        print(char,freq)
