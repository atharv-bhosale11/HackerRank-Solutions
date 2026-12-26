"""
Problem Statement 
Objective
You are given a string S and an integer k.

Your task is to print all possible combinations of length k from the string, allowing individual characters to be repeated more than once.

The combinations must be printed in lexicographically sorted order.
Input Format
A single line containing:
- A string S. 
- An integer k, separated by a space.
Constraints
- The string contains only uppercase English alphabetic characters.
- 1 ≤ k ≤ len(S).
Output Format
Print all possible combinations of length k in lexicographically sorted order.

Print each combination on a separate line.
Sample Input
HACK 2

Sample Output
AA
AC
AH
AK
CC
CH
CK
HH
HK
KK
"""

from itertools import combinations_with_replacement

S, k = input().split()

S = sorted(S)

result = combinations_with_replacement(S,int(k))

for i in result:
    print("".join(i))
