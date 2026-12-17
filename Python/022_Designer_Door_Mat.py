"""
## Problem Statement

Mr. Vincent works in a door mat manufacturing company. One day, he designed a new door mat with the following specifications:

1. The mat size must be **N × M**, where N is an odd natural number and M is 3 times N.
2. The design should have **WELCOME** written in the center.
3. The design pattern should only use the characters `|`, `.` and `-`.

## Sample Designs

**Size: 7 × 21**

```text
---------.|.---------
------.|..|..|.------
---.|..|..|..|..|.---
-------WELCOME-------
---.|..|..|..|..|.---
------.|..|..|.------
---------.|.---------
```

**Size: 11 × 33**

```text
---------------.|.---------------
------------.|..|..|.------------
---------.|..|..|..|..|.---------
------.|..|..|..|..|..|..|.------
---.|..|..|..|..|..|..|..|..|.---
-------------WELCOME-------------
---.|..|..|..|..|..|..|..|..|.---
------.|..|..|..|..|..|..|.------
---------.|..|..|..|..|.---------
------------.|..|..|.------------
---------------.|.---------------
```

## Input Format

A single line containing two space-separated integers, N and M.

## Constraints

- N is an odd natural number.
- M = 3 × N.

## Output Format

Print the designed door mat pattern.

## Sample Input

```text
9 27


## Sample Output

```text
------------.|.------------
---------.|..|..|.---------
------.|..|..|..|..|.------
---.|..|..|..|..|..|..|.---
----------WELCOME----------
---.|..|..|..|..|..|..|.---
------.|..|..|..|..|.------
---------.|..|..|.---------
------------.|.------------

"""
