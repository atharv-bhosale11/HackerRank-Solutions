"""
Problem Statement
You are given a string s. Your task is to swap the case of each character in the string.

In other words:
- Convert all lowercase letters into uppercase letters.
- Convert all uppercase letters into lowercase letters.
- Numbers, spaces, and special characters should remain unchanged.
Example
Example 1:

Input:
Www.HackerRank.com

Output:
wWW.hACKERrANK.COM

Example 2:

Input:
Pythonist 2

Output:
pYTHONIST 2

Function Description
Complete the swap_case function in the editor below.

Parameter:
- string s: The string to modify.
Returns:
- string: The modified string with swapped cases.
Input Format
A single line containing a string s.
Constraints
The string contains alphanumeric characters, spaces, and punctuation.
Sample Input 0
HackerRank.com presents "Pythonist 2".

Sample Output 0
hACKERrANK.COM PRESENTS "pYTHONIST 2".
"""

def swap_case(s): 
    result = ""
    
    for char in s :
        if char.isupper():
            result = result + char.lower()
        else:
            result = result + char.upper()
    
    return result

if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result)
