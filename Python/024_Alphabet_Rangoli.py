"""
Problem Statement
You are given an integer size. Your task is to print an alphabet rangoli of size size.

A rangoli is a pattern made of letters arranged symmetrically in a diamond shape.

Input Format

A single line containing an integer size, representing the size of the rangoli.

Constraints

0 < size < 27
Sample Input
5

Sample Output
--------e--------
------e-d-e------
----e-d-c-d-e----
--e-d-c-b-c-d-e--
e-d-c-b-a-b-c-d-e
--e-d-c-b-c-d-e--
----e-d-c-d-e----
------e-d-e------
--------e--------

Code
def print_rangoli(size):    # Your code goes hereif __name__ == '__main__':    n = int(input())    print_rangoli(n)

Your task
We'll solve this step by step, following your approach.

Step 1: Understand how the letters are generated.

For size = 5, the alphabet sequence is:
a
b
c
d
e

The middle row contains all letters in descending order, followed by ascending order (without repeating the middle letter):
e-d-c-b-a-b-c-d-e
"""
