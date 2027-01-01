"""
Problem Statement: 
Integers Come In All Sizes
Integers in Python can be as large as the available memory allows. Unlike C++ integers (int or long long int), Python integers do not have a fixed size limit.

As we know, the result of exponentiation grows very quickly as the numbers increase.

Let's perform some calculations using very large integers.
Task
Read four numbers: a, b, c, and d, and print the result of:
\[
a^b + c^d
\]
Input Format
Four integers a, b, c, and d are given on four separate lines, respectively.
Constraints
As given in the original HackerRank problem.
Output Format
Print the result of a^b + c^d on one line.
Sample Input
9
29
7
27

Sample Output
4710194409608608369201743232
"""

a = int(input())
b = int(input())
c = int(input()) 
d = int(input())

print(a**b + c**d)
