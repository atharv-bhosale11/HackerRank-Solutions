"""
Problem Statement
You are given a string containing digits.

Your task is to compress consecutive occurrences of the same digit using the groupby() function from Python's itertools module.

For each group of consecutive identical digits:
- Count how many times the digit occurs consecutively.
- Identify the digit.
- Represent the group as a tuple (count, digit).
Print all the resulting tuples in a single line, separated by spaces.
Input Format
A single line containing a string of digits.
Output Format
Print the compressed groups as tuples in the format (count, digit), separated by spaces.
Constraints 
- All characters in the string are digits between 0 and 9.
- The input string contains at least one character.
Sample Input
1222311

Sample Output
(1, 1) (3, 2) (1, 3) (2, 1)
"""

from itertools import groupby

S = input()

for key,group in groupby(S):
    
    count = len(list(group))
    
    print((count,int(key)),end = " ")
