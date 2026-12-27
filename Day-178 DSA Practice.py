# 2016. Maximum Difference Between Increasing Elements
class Solution:
    def maximumDifference(self, nums):
        min_value = nums[0]
        answer = -1
        for num in nums[1:]:
            if num > min_value:
                answer = max(answer, num - min_value)
            min_value = min(min_value, num)
        return answer

# 2017. Grid Game
class Solution:
    def gridGame(self, grid):
        top_remaining = sum(grid[0])
        bottom_remaining = 0
        answer = float("inf")
        for i in range(len(grid[0])):
            top_remaining -= grid[0][i]
            second_score = max(
                top_remaining,
                bottom_remaining
            )
            answer = min(answ
