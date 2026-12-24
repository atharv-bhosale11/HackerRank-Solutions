"""
Problem Statement
Objective
Given two sets of integers, print their symmetric difference in ascending order.

Symmetric difference means the elements that exist in either set but do not exist in both sets.
Input Format
1. The first line contains an integer M, the number of elements in set A.
2. The second line contains M space-separated integers representing set A.
3. The third line contains an integer N, the number of elements in set B.
4. The fourth line contains N space-separated integers representing set B.
Output Format
Print the symmetric difference integers in ascending order, one integer per line.
Sample Input 
4
2 4 5 9
4
2 4 11 12

Sample Output
5
9
11
12
"""

M = int(input())

A = set(map(int,(input().split())))

N = int(input())

B = set(map(int,(input().split())))

result= A.symmetric_difference(B)

for i in sorted(result):
    print(i)
