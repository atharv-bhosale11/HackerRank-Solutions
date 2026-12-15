"""
Problem Statement
You are given an integer n and n space-separated integers.

Your task is to:
1. Read the integer n, which represents the number of elements.
2. Read n space-separated integers.
3. Convert those integers into a tuple.
4. Calculate the hash value of that tuple using Python's built-in hash() function.
5. Print the hash value.
Input Format
- The first line contains an integer n, denoting the number of elements in the tuple.
- The second line contains n space-separated integers describing the elements of the tuple.
Output Format
Print the hash value of the tuple.
""" 

if __name__ == '__main__':
    n = int(input())
    integer_list = map(int, input().split())
    print(hash(tuple(integer_list)))
