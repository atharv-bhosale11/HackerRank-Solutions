"""
Problem Statement: 

itertools.combinations()
You are given a list of lowercase English letters and an integer k.

You need to select exactly k indices from the list, where every possible combination of indices has an equal probability of being selected.

Your task is to calculate the probability that at least one selected index contains the letter 'a'.

Print the probability rounded to 3 decimal places.
Input Format
The input consists of three lines:
1. An integer n, representing the number of letters in the list.
2. n space-separated lowercase English letters.
3. An integer k, representing the number of indices to select.
Output Format
Print a single number representing the probability that at least one selected index contains the letter 'a'.
Sample Input
4
a a c d
2

Sample Output
0.8333

All possible combinations are:
(a, a)
(a, c)
(a, d)
(a, c)
(a, d)
(c, d)

There are 6 possible combinations.

Out of these, 5 combinations contain at least one 'a'.

Therefore:

Probability = 5 / 6 = 0.8333
"""

from itertools import combinations 

n = int(input())

letters = input().split()

k = int(input())

result = list(combinations(letters,k))

count = 0

for i in result:
    if 'a' in i:
        count = count + 1
        
print(count /  len(result)) 
