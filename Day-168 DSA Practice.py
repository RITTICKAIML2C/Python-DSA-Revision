# 1790. Check if One String Swap Can Make Strings Equal
class Solution:
    def areAlmostEqual(self, s1, s2):
        diff = []
        for a, b in zip(s1, s2):
            if a != b:
                diff.append((a, b))
        if not diff:
            return True
        if len(diff) != 2:
            return False
        return (
            diff[0][0] == diff[1][1]
            and diff[0][1] == diff[1][0]
        )

# 1814. Count Nice Pairs in an Array
from collections import defaultdict

class Solution:
    def countNicePairs(self, nums):
        MOD = 10**9 + 7
        freq = defaultdict(int)
        result = 0
        for num in nums:
            reversed_num = int(str(num)[::-1])
            key = num - reversed_num
            result = (result + freq[key]) % MOD
            freq[key] += 1
        return result
