"""
Problem Statement 
When users post an update on social media, such as a URL, image, or status update, other users in their network can view the new post on their news feed.

Users can also see exactly when the post was published, i.e., how many hours, minutes, or seconds ago.

Since posts can be published and viewed in different time zones, this can be confusing.

You are given two timestamps of one such post in the following format:
Day dd Mon yyyy hh:mm:ss +xxxx
Here, +xxxx represents the time zone.

Your task is to print the absolute difference (in seconds) between the two timestamps.
Input Format
- The first line contains T, the number of test cases.
- Each test case contains two lines, representing the two timestamps.
Constraints
- Input contains only valid timestamps.
Output Format
Print the absolute difference between the two timestamps in seconds.
Sample Input 0
2
Sun 10 May 2015 13:54:36 -0700
Sun 10 May 2015 13:54:36 -0000
Sat 02 May 2015 19:54:36 +0530
Fri 01 May 2015 13:54:36 -0000
Sample Output 0
25200
88200
Explanation 0
First query:

The time difference between the two timestamps is 7 hours.

7 × 60 × 60 = 25200 seconds

Second query:

After adjusting for the time zones, the difference is 1 day and 30 minutes.

(24 × 60 × 60) + (30 × 60) = 88200 seconds
"""
