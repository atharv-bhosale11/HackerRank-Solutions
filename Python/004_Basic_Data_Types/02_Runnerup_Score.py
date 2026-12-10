"""
Problem Statement
Given the participants' score sheet for your University Sports Day, you are required to find the runner-up score.

You are given n scores. Store them in a list and find the score of the runner-up.
Input Format
- The first line contains n.
- The second line contains an array of n integers, each separated by a space.
Constraints
- 2 ≤ n ≤ 10
- -100 ≤ score[i] ≤ 100
"""

if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    
arr = list(arr)
arr = list(set(arr))

arr.sort(reverse = True)

print(arr[1])
