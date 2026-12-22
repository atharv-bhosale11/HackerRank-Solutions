"""
Problem Statement
The defaultdict is a container available in Python's collections module.

It is similar to a normal Python dictionary (dict), but it automatically assigns a default value when a key does not exist.

In this challenge, you are given two groups of words: Group A and Group B.
- Group A contains n words. Words may be repeated.
- Group B contains m words. Words may also be repeated.
Your task is to check each word in Group B and find all the positions where that word appears in Group A.

Important: The positions must be 1-indexed (the first position is 1, not 0).

If a word from Group B does not appear in Group A, print -1.
Input Format
1. The first line contains two integers, n and m, separated by a space.
   - n represents the number of words in Group A.
   - m represents the number of words in Group B.
2. The next n lines contain the words belonging to Group A.
3. The next m lines contain the words belonging to Group B.
Constraints
The input follows the constraints specified in the original HackerRank problem.
Output Format
Print m lines.

For each word in Group B:
- Print all the positions where that word occurs in Group A, separated by spaces.
- If the word does not appear in Group A, print -1.
Sample Input
5 2
a
a
b
a
b
a
b

Sample Output
1 2 4
3 5

Explanation
Group A contains:
Position	Word
1	a
2	a
3	b
4	a
5	b
Group B contains:
a
b

For the first word (a):

The word a appears at positions 1, 2 and 4 in Group A.

Output:
1 2 4

For the second word (b):

The word b appears at positions 3 and 5 in Group A.

Output:
3 5
"""

from collections import defaultdict

n, m = map(int,input().split())

A = defaultdict(list)

for i in range(n):
    word = input()
    A[word].append(i + 1)
    
for i in range(m):
    word = input()
    
    if word in A:
        print(*A[word])
    else:
        print(-1)
 
