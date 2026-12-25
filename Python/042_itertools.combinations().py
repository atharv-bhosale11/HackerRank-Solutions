"""
Problem Statement
Objective
You are given a string S and an integer k.

Your task is to print all possible combinations of the string's characters, from length 1 up to length k, in lexicographically sorted order.
Input Format
A single line containing:
- A string S.
- An integer k, separated by a space.
Constraints
- The string contains only uppercase English alphabetic characters.
- 1 ≤ k ≤ len(S).
Output Format
Print all possible combinations of the string's characters, from length 1 to k, in lexicographically sorted order.

Print each combination on a separate line.
Sample Input 
HACK 2

Sample Output
A
C
H
K
AC
AH
AK
CH
CK
HK
"""

from itertools import combinations

S, k = input().split()

S = sorted(S)

for i in range(1,int(k) + 1):
    result = combinations(S,i)
    
    for j in result:
        print("".join(j))
