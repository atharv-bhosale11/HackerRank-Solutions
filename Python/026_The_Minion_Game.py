"""
Problem Statement
Kevin and Stuart are playing The Minion Game. Both players are given the same uppercase string. Their task is to create all possible substrings from that string.
Game Rules
1. Both players use the same input string.
2. Stuart creates substrings that start with a consonant.
3. Kevin creates substrings that start with a vowel.
4. A substring is a continuous sequence of characters from the original string.
5. The game ends when all possible substrings have been considered.
Scoring Rules
- A player gets 1 point for every occurrence of a substring in the original string.
- If a substring occurs multiple times, each occurrence contributes to the score.
Example
Input:
BANANA

Kevin creates vowel-starting substrings, such as A, AN, ANA, etc.

Stuart creates consonant-starting substrings, such as B, BA, BAN, etc.

For example:
- Kevin's substring ANA occurs twice in BANANA, so Kevin gets 2 points.
- Stuart receives points for every substring starting with a consonant.
Task
Determine the winner and their total score.
Function Description
Complete the function minion_game(string).

Parameter:
- string: The uppercase input string.
Output:
Print the winner's name and score, separated by a space.
- Print Kevin score if Kevin wins.
- Print Stuart score if Stuart wins.
- Print Draw if both scores are equal.
Input Format
A single line containing an uppercase string.
Constraints
- The string contains only uppercase English letters (A–Z).
Sample Input
BANANA

Sample Output
Stuart 12
"""

def minion_game(string):
    kevin = 0
    stuart = 0
    
    vowels ="AEIOU"
    
    for i in range(len(string)):
        points = len(string) - i
        
        if string[i] in vowels:
            kevin = kevin + points
        else:
            stuart = stuart + points
            
    if  kevin > stuart:
        print("Kevin",kevin)
    elif stuart > kevin:
        print("Stuart",stuart)
    else:
        print("Draw")
        
if __name__ == '__main__':
    s = input()
    minion_game(s)
