"""
Problem Statement: 
Maximize It!
You are given K lists, each containing some integers.

You must select exactly one element from each list.

Your task is to maximize the following expression:
\[
S = (a_1^2 + a_2^2 + \cdots + a_K^2) \bmod M
\]
Where:
- K = Number of lists. 
- M = Modulo value.
- a₁, a₂, ..., aₖ = Selected elements from each list.
- % = Modulo operator (returns the remainder).
Important:
- You must select exactly one element from every list.
- You do not necessarily need to select the largest element.
- Square each selected element.
- Add all the squared values.
- Apply the modulo operation.
- Find the maximum possible result.
Input Format
- The first line contains two space-separated integers K and M.
- The next K lines each contain:
  - An integer N, representing the number of elements in that list.
  - N space-separated integers representing the elements.
Output Format
Print a single integer representing the maximum possible value of S.
Sample Input
3 1000
2 5 4
3 7 8 9
5 5 7 8 9 10

Sample Output
206
"""

from itertools import product

K, M = map(int,input().split())

lists =[]

for i in range(K):
    data = list(map(int, input().split()))
    lists.append(data[1:])
    
result = 0

for i in product(*lists):
    total = 0
    
    for x in i:
        total = total + x**2
    
    value = total % M
    
    result = max(result,value)
    
print(result)
