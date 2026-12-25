"""
Problem Statement
Objective
You are given a string S.

Your task is to determine whether S is a valid regular expression (RegEx) or not.
Input Format
- The first line contains an integer T, representing the number of test cases.
- The next T lines contain a regular expression string.
Output Format
For each test case, print True if the string is a valid regular expression; otherwise, print False.
Sample Input
2
.*\+ 
.*+

Sample Output
True
False
"""

import re

for _ in range(int(raw_input())):
    try:
        re.compile(raw_input())
        print(True)
    except re.error:
        print(False)
