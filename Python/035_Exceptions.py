"""
Problem Statement
Errors that occur during program execution are called exceptions.

Python provides different types of exceptions. Two common examples are:
1. ZeroDivisionError
This exception occurs when you try to divide a number by zero.

Example:
a = 1b = 0print(a // b)

Output:
ZeroDivisionError: integer division or modulo by zero
 
2. ValueError
This exception occurs when a function receives an inappropriate value.

Example:
a = '1'b = '$'print(int(a) // int(b))

Output:
ValueError: invalid literal for int() with base 10: '$'

Handling Exceptions
Python provides try and except blocks to handle exceptions.

Example:
try:    print(1 // 0)except ZeroDivisionError as e:    print("Error Code:", e)

Output:
Error Code: integer division or modulo by zero

Task
You are given two values, a and b.

Your task is to perform integer division of a by b and print the result.

If a ZeroDivisionError or ValueError occurs, print the corresponding error message instead of terminating the program.
Input Format
1. The first line contains an integer T, representing the number of test cases.
2. The next T lines each contain two space-separated values, a and b.
Constraints
The input follows the constraints specified in the original HackerRank problem.
Output Format
For each test case:
- Print the integer division result (a // b).
- If a ZeroDivisionError or ValueError occurs, print the error message in the following format:
Error Code: error_message

Sample Input
3
1 0
2 $
3 1

Sample Output
Error Code: integer division or modulo by zero
Error Code: invalid literal for int() with base 10: '$'
3
"""

T = int(input())

for i in range(T):
    try:
        a, b = input().split()
        
        result = int(a) // int (b)
        
        print(result)

    except ZeroDivisionError as e:
        print("Error Code:",e)
        
    except ValueError as e:
        print("Error Code:",e)
