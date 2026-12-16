"""
Problem Statement
In Python, strings are immutable, which means their characters cannot be changed directly.

For example:
string = "abracadabra"string[5] = 'k'


This produces a TypeError because strings do not support item assignment.

To modify a string, you can:
1. Convert the string into a list, change the required character, and join it back.
2. Use string slicing to create a modified string.
Task
You are given a string. Your task is to change the character at a given index and print the modified string.
Function Description
Complete the mutate_string function.

Parameters:
- string: The original string.
- position: The index of the character to change.
- character: The new character to insert at that index.
Returns:
- A string containing the modified string.
Input Format
- The first line contains the original string.
- The second line contains an integer (index position) and a character, separated by a space.
Constraints
- The string contains only lowercase English alphabetic letters.
- The index position is within the valid range of the string.
Sample Input
abracadabra
5 k

Sample Output
abrackdabra
"""

def mutate_string(string, position, character):
    part1 = string[:position]
    part2 = character
    part3 = string[position + 1:]
    result = part1 + part2+part3
    return result 

if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)
