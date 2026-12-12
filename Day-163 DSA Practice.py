# 1140. Stone Game II
class Solution:
    def stoneGameII(self, piles):
        n = len(piles)
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]
        memo = {}
        def dp(i, m):
            if i >= n:
                return 0
            if 2 * m >= n - i:
                return suffix[i]
            if (i, m) in memo:
                return memo[(i, m)]
            best = 0
            for x in range(1, 2 * m + 1):
                best = max(
                    best,
                    suffix[i] - dp(i + x, max(m, x))
                )
            memo[(i, m)] = best
            return best
        return dp(0, 1)

# 1603. Design Parking System
class ParkingSystem:
    def __init__(self, big, medium, small):
        self.spaces = [0, big, medium, small]
    def addCar(self, carType):
        if self.spaces[carType] > 0:
            self.spaces[carType] -= 1
            return True
        return False
