"""
Problem Statement
Polar coordinates are an alternative way of representing Cartesian coordinates or complex numbers.

A complex number is represented using two parts:
- Real part (a): The real value.
- Imaginary part (b): The imaginary value.
A complex number can be written as:

z = a + bj

Here, j represents the imaginary unit.

A polar coordinate is represented using two values:
1. Modulus (r): The distance from the origin to the complex number.
2. Phase (φ): The angle measured counterclockwise from the positive x-axis to the complex number.
Python's cmath module provides mathematical functions for working with complex numbers.
Task
You are given a complex number z.

Your task is to convert it into polar coordinates and print:
- The modulus of the complex number.
- The phase of the complex number.
Input Format
A single line containing a valid complex number.

Note: You can use Python's complex() function to convert the input into a complex number.
Constraints
The given input is a valid complex number.
Output Format
Print two lines:
- First line: The modulus of the complex number.
- Second line: The phase of the complex number.
The output should be correct up to 3 decimal places.
Sample Input
1+2j

Sample Output
2.23606797749979
1.1071487177940904
"""

from cmath import phase

z = complex(input())

print(abs(z))
print(phase(z))
