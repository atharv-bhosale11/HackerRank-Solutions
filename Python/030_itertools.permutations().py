"""
Problem Statement
You are given a string S and an integer k.

Your task is to generate and print all possible permutations of length k from the given string S.

The permutations must be printed in lexicographically sorted order (dictionary order), with each permutation on a separate line.
Input Format
A single line containing:
- A string S.
- An integer k, separated by a space.
Constraints
- The string contains only uppercase English alphabetic characters.
- The given string and integer follow the original HackerRank constraints.
Output Format
Print all possible permutations of length k in lexicographically sorted order, with each permutation on a separate line.
Sample Input
HACK 2

Sample Output
AC
AH
AK
CA
CH
CK
HA
HC
HK
KA
KC
KH
"""

from itertools import permutations

S, k = input().split()

result = permutations(sorted(S),int(k))

for i in result:
    print("".join(i))  
