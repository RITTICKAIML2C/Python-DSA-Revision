# 1768. Merge Strings Alternately
class Solution:
    def mergeAlternately(self, word1, word2):
        result = []
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                result.append(word1[i])
            if i < len(word2):
                result.append(word2[i])
        return "".join(result)

# 1770. Maximum Score from Performing Multiplication Operations
class Solution:
    def maximumScore(self, nums, multipliers):
        n = len(nums)
        m = len(multipliers)
        dp = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            next_dp = [0] * (i + 1)
            for left in range(i + 1):
                right = n - 1 - (i - left)
                mult = multipliers[i]
                take_left = (
                    mult * nums[left] + dp[left + 1]
                )
                take_right = (
                    mult * nums[right] + dp[left]
                )
                next_dp[left] = max(
                    take_left, take_right
                )
            dp = next_dp
        return dp[0]
