"""
Problem Statement:
Mod Divmod – Power - Mod Power
You are given three integers: a, b, and m.

Your task is to print two results:
1. The first line should contain the result of pow(a, b).
2. The second line should contain the result of pow(a, b, m).
Understanding the Power Function
Python supports two ways to calculate powers:
pow(a, b)

or
a ** b

Both calculate a raised to the power of b.

You can also calculate power with modulo:
pow(a, b, m)

This calculates (a ** b) % m.
Input Format
Three lines containing:
- First line: Integer a.
- Second line: Integer b.
- Third line: Integer m.
Output Format
Print two lines:
- First line: pow(a, b).
- Second line: pow(a, b, m).
Sample Input
3
4
5

Sample Output
81
1
"""

a = int(input())
b = int(input())
m = int(input())

print(pow(a,b))
print(pow(a,b,m))
 
