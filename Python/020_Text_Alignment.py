"""
Problem Statement

In Python, a string of text can be aligned left, right, and center using the following built-in string methods:

1. .ljust(width)

This method returns a left-aligned string of length width.

Example:

width = 20
print('HackerRank'.ljust(width, '-'))

Output:

HackerRank----------

2. .center(width)

This method returns a center-aligned string of length width.

Example:

width = 20
print('HackerRank'.center(width, '-'))

Output:

-----HackerRank-----

3. .rjust(width)

This method returns a right-aligned string of length width.

Example:

width = 20
print('HackerRank'.rjust(width, '-'))

Output:

----------HackerRank

Task

You are given a partial code that is used for generating the HackerRank Logo of variable thickness.

Your task is to replace the blank (______) with rjust, ljust, or center to generate the desired logo.

Input Format

A single line containing the thickness value for the logo.

Constraints

The thickness must be an odd number.

thickness represents the width of the logo's letter pattern.

Output Format

Print the desired HackerRank logo.

Sample Input

5

Sample Output

    H    
   HHH   
  HHHHH  
 HHHHHHH 
HHHHHHHHH
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHHHHHHHHHHHHHHHHHHHHHH   
  HHHHHHHHHHHHHHHHHHHHHHHHH   
  HHHHHHHHHHHHHHHHHHHHHHHHH   
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
  HHHHH               HHHHH             
                    HHHHHHHHH 
                     HHHHHHH  
                      HHHHH   
                       HHH    
                        H 
"""
