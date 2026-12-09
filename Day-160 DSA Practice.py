# 1588. Sum of All Odd Length Subarrays
class Solution:
    def sumOddLengthSubarrays(self, arr):
        n = len(arr)
        total = 0
        for i in range(n):
            left = i + 1
            right = n - i
            count = (left * right + 1) // 2
            total += arr[i] * count
        return total

# 712. Minimum ASCII Delete Sum for Two Strings
class Solution:
    def minimumDeleteSum(self, s1, s2):
        m, n = len(s1), len(s2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m - 1, -1, -1):
            dp[i][n] = ord(s1[i]) + dp[i + 1][n]
        for j in range(n - 1, -1, -1):
            dp[m][j] = ord(s2[j]) + dp[m][j + 1]
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if s1[i] == s2[j]:
                    dp[i][j] = dp[i + 1][j + 1]
                else:
                    dp[i][j] = min(
                        ord(s1[i]) + dp[i + 1][j],
                        ord(s2[j]) + dp[i][j + 1]
                    )
        return dp[0][0]
