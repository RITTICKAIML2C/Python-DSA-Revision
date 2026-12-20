#1903 Largest Odd Number in String
class Solution:
    def largestOddNumber(self, num):
        for i in range(len(num) - 1, -1, -1):
            if int(num[i]) % 2 == 1:
                return num[:i + 1]
        return ""

# 1894. Find the Student that Will Replace the Chalk
class Solution:
    def chalkReplacer(self, chalk, k):
        total = sum(chalk)
        remaining = k % total
        for i, required in enumerate(chalk):
            if remaining < required:
                return i
            remaining -= required
        return 0
