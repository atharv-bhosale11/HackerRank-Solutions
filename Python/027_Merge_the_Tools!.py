"""
Problem Statement
You are given a string s of length n and an integer k, where k is a factor of n.

You need to divide the string s into n/k equal-sized substrings, each containing exactly k consecutive characters.

For each substring, create a new string by removing all repeated characters while:
- Keeping only the first occurrence of each character.
- Maintaining the original order of characters.
Finally, print each modified substring on a separate line.
Function Description
Complete the function merge_the_tools(string, k).

Parameters:
- string s: The input string to analyze.
- int k: The length of each substring.
Output:

Print each modified substring on a new line. The function does not need to return anything.
Input Format
- The first line contains a string s.
- The second line contains an integer k, representing the length of each substring.
Constraints
- 1 ≤ |s| ≤ 10⁴
- 1 ≤ k ≤ |s|
- k is a factor of the length of s.
Sample Input
AABCAAADA
3
Sample Output
AB
CA
AD
Explanation
The original string is divided into three equal-sized substrings:
AAB
CAA
ADA
After removing repeated characters while preserving their original order:
Original Substring	Modified Substring
AAB	AB
CAA	CA
ADA	AD
Therefore, the final output is:
AB
CA
AD
"""

def merge_the_tools(string, k):
    # your code goes here
    
    for i in range(0,len(string),k):        
        substring = string[i:i+k] 
        
        result = ""
        
        for char in substring: 
            if char not in result:
                result = result + char
        print(result)
        
if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)
