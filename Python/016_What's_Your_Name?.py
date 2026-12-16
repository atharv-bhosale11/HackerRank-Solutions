"""
Problem Statement
You are given the first name and last name of a person on two different lines.
Your task is to read both names and print the following message:
Hello firstname lastname! You just delved into python.
Replace firstname and lastname with the actual first name and last name.

Function Description
Complete the print_full_name function.
Parameters:
- string first: The first name.
- string last: The last name.
Prints:
- A greeting message in the following format:
Hello first last! You just delved into python.

Input Format
- The first line contains the first name.
- The second line contains the last name.

Constraints
The length of the first and last names is each ≤ 10.

Sample Input 0
Ross
Taylor

Sample Output 0
Hello Ross Taylor! You just delved into python.
"""

#
# Complete the 'print_full_name' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING first
#  2. STRING last
#

def print_full_name(first, last):
    print(f"Hello {first} {last}! You just delved into python.")


if __name__ == '__main__':
    first_name = input()
    last_name = input()
    print_full_name(first_name, last_name)
