"""
Problem Statement
Python has built-in string validation methods for basic data. These methods can check whether a string contains alphanumeric characters, alphabetical characters, digits, lowercase characters, and uppercase characters.

The following methods are used:
- str.isalnum() – Checks whether all characters are alphanumeric (a-z, A-Z and 0-9).
- str.isalpha() – Checks whether all characters are alphabetical (a-z and A-Z).
- str.isdigit() – Checks whether all characters are digits (0-9).
- str.islower() – Checks whether all cased characters are lowercase.
- str.isupper() – Checks whether all cased characters are uppercase.
Task
You are given a string s.

Your task is to find out whether the string contains:
1. Alphanumeric characters.
2. Alphabetical characters.
3. Digits.
4. Lowercase characters.
5. Uppercase characters.
Input Format
A single line containing a string s.
Constraints
The string contains printable characters.
Output Format
Print five lines:
1. Print True if the string contains at least one alphanumeric character; otherwise, print False.
2. Print True if the string contains at least one alphabetical character; otherwise, print False.
3. Print True if the string contains at least one digit; otherwise, print False.
4. Print True if the string contains at least one lowercase character; otherwise, print False.
5. Print True if the string contains at least one uppercase character; otherwise, print False.
Sample Input
qA2

Sample Output
True
True
True
True
True
"""

if __name__ == '__main__':
    s = input()
    
for char in s:
    if char.isalnum():
        print(True)
        break
else:
        print(False)
        
for char in s:
    if char.isalpha():
        print(True)
        break
else:
        print(False)

for char in s:
    if char.isdigit():
        print(True)
        break
else:
        print(False)
        
for char in s:
    if char.islower():
        print(True)
        break
else:
        print(False)
        
for char in s:
    if char.isupper():
        print(True)
        break
else:
        print(False)
