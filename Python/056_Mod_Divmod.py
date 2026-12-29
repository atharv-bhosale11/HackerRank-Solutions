"""
Problem Statement: 

Python – Mod Divmod
One of the built-in functions in Python is divmod(). It takes two integers, a and b, as arguments and returns a tuple containing:
- The quotient of a divided by b.
- The remainder of a divided by b.
For example:
print(divmod(177, 10))

Output:
(17, 7)
 
Here:
- Integer division: 177 // 10 = 17
- Modulo operation: 177 % 10 = 7
Task
Read two integers, a and b, from the user and print the following three results on separate lines:
1. The integer division of a by b (a // b).
2. The modulo operation (a % b).
3. The result of divmod(a, b).
Input Format
- The first line contains an integer a.
- The second line contains an integer b.
Output Format
Print three lines:
1. Integer division result.
2. Modulo result.
3. Divmod result.
Sample Input
177
10

Sample Output
17
7
(17, 7)
"""

a = int(input())
b = int(input())

print(a // b)

print(a % b)

print(divmod(a,b))
