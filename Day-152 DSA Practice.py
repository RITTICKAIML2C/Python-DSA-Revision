# 1289. Minimum Falling Path Sum II
class Solution:
    def minFallingPathSum(self, grid):
        n = len(grid)
        dp = grid[0][:]
        for i in range(1, n):
            curr = [0] * n
            for j in range(n):
                best = min(
                    dp[k] for k in range(n) if k != j
                )
                curr[j] = grid[i][j] + best
            dp = curr
        return min(dp)

# 1460. Make Two Arrays Equal by Reversing Subarrays
class Solution:
    def canBeEqual(self, target, arr):
        return sorted(target) == sorted(arr) 
