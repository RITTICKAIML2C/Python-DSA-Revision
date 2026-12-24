# 1979. Find Greatest Common Divisor of Array
from math import gcd
class Solution:
    def findGCD(self, nums):
        return gcd(min(nums), max(nums))


# 1981. Minimize the Difference Between Target and Chosen Elements
class Solution:
    def minimizeTheDifference(self, mat, target):
        possible = {0}
        for row in mat:
            next_sums = set()
            for current in possible:
                for value in row:
                    next_sums.add(current + value)
            possible = next_sums
        return min(abs(total - target) for total in possible)
      
