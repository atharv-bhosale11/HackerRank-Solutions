"""
Problem Statement: 

Piling Up
There is a horizontal row of cubes. Each cube has a different or equal side length.

Your task is to create a vertical pile of cubes by following these rules:
1. You can pick a cube only from the leftmost or rightmost end of the row.
2. Each cube placed on top must have a side length less than or equal to the cube below it.
3. You cannot rearrange the cubes after picking them.
Print Yes if it is possible to build the vertical pile. Otherwise, print No.
Input Format
- The first line contains an integer T, the number of test cases.
- For each test case:
  - The first line contains an integer n, the number of cubes.
  - The second line contains n space-separated integers representing the side lengths of the cubes.
Output Format
For each test case, print:
- Yes if the cubes can be stacked according to the rules.
- No otherwise.
Sample Input
2
6
4 3 2 1 3 4
3
1 3 2

Sample Output
Yes
No
"""


T = int(input())

for i in range(T):

    n = int(input())

    blocks = list(map(int, input().split()))

    top = float('inf')

    while blocks:
        if blocks[0] >= blocks[-1]:
            cube = blocks.pop(0)

        else:
            cube = blocks.pop()

        if cube <= top:
            top = cube

        else:
            break
            
    if not blocks:
        print("Yes")

    else:
        print("No")

