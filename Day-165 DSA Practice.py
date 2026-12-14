# 1732. Find the Highest Altitude
class Solution:
    def largestAltitude(self, gain):
        altitude = 0
        highest = 0
        for change in gain:
            altitude += change
            highest = max(highest, altitude)
        return highest

# 1525. Number of Good Ways to Split a String
class Solution:
    def numSplits(self, s):
        left = set()
        right_count = {}
        for char in s:
            right_count[char] = right_count.get(char, 0) + 1
        result = 0
        for i in range(len(s) - 1):
            char = s[i]
            left.add(char)
            right_count[char] -= 1
            if right_count[char] == 0:
                del right_count[char]
            if len(left) == len(right_count):
                result += 1
        return result
