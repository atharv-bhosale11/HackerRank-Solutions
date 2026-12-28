"""
Problem Statement: 

Triangle Quest
You are given a positive integer n.

Your task is to print a palindromic triangle of size n.
Example
For n = 5, the triangle should look like this:
1
121
12321
1234321
123454321

Input Format
A single line containing a positive integer n.
Output Format
Print the palindromic triangle of size n.
Sample Input
5

Sample Output
1
121
12321
1234321
123454321
"""

for i in range(1,int(input())+1):
    print((10**i // 9)**2)
 
