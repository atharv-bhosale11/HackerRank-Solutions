"""
Problem Statement
Python's calendar module provides useful functions for working with calendars and dates.

In this challenge, you are given a date consisting of a month, day, and year.

Your task is to determine which day of the week falls on that date.

For example, a date might fall on Monday, Tuesday, Wednesday, etc.
Input Format
A single line containing three space-separated integers:
- MM – Month
- DD – Day
- YYYY – Year
The date is provided in the format:
MM DD YYYY
Constraints
The input date is a valid date.
Output Format 
Print the correct day of the week in capital letters.
Sample Input
08 05 2015
Sample Output
WEDNESDAY
Explanation
The given date is:
- Month: August (08)
- Day: 5
- Year: 2015
August 5, 2015, was a Wednesday.

Therefore, the output is:
WEDNESDAY
"""

import calendar

month, day, year = map(int,input().split())

result = calendar.weekday(year,month,day)

print(calendr.day_name[result].upper())
