"""
Problem Statement
Ms. Gabriel Williams is a botany professor at District College.

One day, she asks her student Mickey to calculate the average height of all plants with distinct heights in her greenhouse.

You are given a list of integers representing the heights of plants.

Your task is to:
1. Remove duplicate heights from the list using a Python set.
2. Calculate the sum of all distinct heights.
3. Divide the sum by the number of distinct heights.
4. Return the average rounded to 3 decimal places.
Formula
Average is calculated as:
\[
Average = \frac{\text{Sum of distinct heights}}{\text{Number of distinct heights}}
\]
Function Description
Complete the average function.

Parameter:
- arr: A list of integers representing plant heights.
Returns:
- A float representing the average height of distinct plants, rounded to 3 decimal places.
Input Format
- The first line contains an integer N, representing the number of plants.
- The second line contains N space-separated integers representing the heights of the plants.
Constraints
The input follows the constraints specified in the original HackerRank problem.
Sample Input
10
161 182 161 154 176 170 167 171 170 174

Sample Output
169.375

Explanation
The original list is:
[161, 182, 161, 154, 176, 170, 167, 171, 170, 174]

After removing duplicates using set():
{161, 182, 154, 176, 170, 167, 171, 174}

There are 8 distinct heights.

Their sum is:
161 + 182 + 154 + 176 + 170 + 167 + 171 + 174 = 1355

Average:
1355 / 8 = 169.375

Therefore, the output is:
169.375
"""

def average(array): 
    # your code goes here
    unique = set(array) 
    
    total = sum(unique)
    
    result = total / len(unique)
    
    return round(result,3)
    

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)
