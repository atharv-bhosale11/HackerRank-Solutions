"""
Problem Statement
Objective
You are given a collection of country stamps.

Your task is to find the total number of distinct countries represented in the collection.

A country should be counted only once, even if multiple stamps belong to that country.
Input Format
- The first line contains an integer N, representing the total number of country stamps.
- The next N lines contain the names of the countries where the stamps are from.
Output Format
Print the total number of distinct country stamps on a single line. 
Sample Input
7
UK
China
USA
France
New Zealand
UK
France

Sample Output
5
"""

N = int(input())

countries = set()

for i in range(N):
    counrty = input()
    countries.add(counrty)

print(len(countries))

