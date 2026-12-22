# 1935. Maximum Number of Words You Can Type
class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        broken = set(brokenLetters)
        count = 0
        for word in text.split():
            if not any(char in broken for char in word):
                count += 1
        return count

# 1937. Maximum Number of Points with Cost
class Solution:
    def maxPoints(self, points):
        dp = points[0][:]
        for row in points[1:]:
            n = len(row)
            left = [0] * n
            right = [0] * n
            left[0] = dp[0]
            for j in range(1, n):
                left[j] = max(dp[j], left[j - 1] - 1)
            right[-1] = dp[-1]
            for j in range(n - 2, -1, -1):
                right[j] = max(dp[j], right[j + 1] - 1)
            dp = [
                row[j] + max(left[j], right[j])
                for j in range(n)
            ]
        return max(dp)


