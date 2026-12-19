"""
Problem Statement
You are given two lists, A and B. Your task is to calculate their Cartesian Product using Python's itertools.product() function.

The Cartesian product of two lists contains all possible ordered pairs (a, b), where a comes from list A and b comes from list B.
Example
Input:
A = [1, 2]
B = [3, 4]

Cartesian Product:
[(1, 3), (1, 4), (2, 3), (2, 4)]

Input Format
- The first line contains space-separated integers representing list A.
- The second line contains space-separated integers representing list B.
Constraints
- Both lists contain sorted integers.
- Neither list contains duplicate elements.
Output Format
Print the Cartesian product of A and B as space-separated tuples.
Sample Input
1 2
3 4

Sample Output
(1, 3) (1, 4) (2, 3) (2, 4)
"""

from itertools import product

A = list(map(int,input().split())) 
B = list(map(int,input().split()))

result = product(A,B)

print(*result)
