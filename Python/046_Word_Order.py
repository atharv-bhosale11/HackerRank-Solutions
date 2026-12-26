"""
Problem Statement
Objective
You are given n words. Some words may appear more than once.

Your task is to:
1. Count the number of distinct words.
2. Count how many times each distinct word appears.
3. Display the occurrence counts in the order in which the words first appeared in the input.
Input Format
- The first line contains an integer n, representing the number of words.
- The next n lines each contain one word.
Constraints
- The sum of the lengths of all words does not exceed the specified constraint.
- All words contain only lowercase English letters.
Output Format
Print two lines:
- First line: The number of distinct words.
- Second line: The number of occurrences of each distinct word, separated by spaces, following their order of first appearance.
Sample Input
4
bcdef
abcdefg
bcde
bcdef

Sample Output
3
2 1 1
""" 

n = int(input())

words = {}

for i in range(n): 
    word = input() 
    
    if word in words:  
        words[word] = words[word]  + 1
    else:
        words[word] = 1
        
print(len(words)) 
print(*words.values())
