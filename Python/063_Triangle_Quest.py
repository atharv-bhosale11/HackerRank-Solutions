"""
Problem Statement: 

Print a Numbered Triangle
You are given a positive integer n.

Print a numerical triangle of height n as shown below.
Sample Pattern
For n = 5:
1
22
333 
4444
55555
Task
Print the numerical triangle using only:
- Arithmetic operations.
- A single for loop.
- A single print() statement.
Important:
- Use no more than two lines of code.
- The first line (for statement) is already provided.
- You only need to complete the print() statement.
- Do not use anything related to strings.
Input Format
A single line containing an integer n.
Constraints
As given in the original HackerRank problem.
Output Format
Print n lines as shown in the numerical triangle.
Sample Input
5
Sample Output
1
22
333
4444
55555
"""

for i in range(1, int(input())): print(i * (10**i - 1) // 9)
