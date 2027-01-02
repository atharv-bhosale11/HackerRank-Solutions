"""
Problem Statement: 

Check Subset
You are given two sets, A and B.

Your task is to check whether set A is a subset of set B.
- If every element of set A is present in set B, print True.
- If even one element of set A is not present in set B, print False.
Input Format
1. The first line contains the number of test cases, T.
2. For each test case:
   - The first line contains the number of elements in set A.
   - The second line contains the space-separated elements of set A.
   - The third line contains the number of elements in set B.
   - The fourth line contains the space-separated elements of set B.
Constraints
As given in the original HackerRank problem.
Output Format
Print True or False for each test case on a separate line.
Sample Input
3
5
1 2 3 5 6
9
9 8 5 6 3 2 1 4 7
1
2
5
3 6 5 4 1
7
1 2 3 5 6 8 9
3
9 8 2

Sample Output
True
False
False
"""

T = int(input())

for i in range(T):
    n = int(input())
    A = set(map(int,input().split()))
    
    m = int(input())
    B = set(map(int,input().split()))
    
    print(A.issubset(B))
