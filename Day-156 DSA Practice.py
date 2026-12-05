# 1552. Magnetic Force Between Two Balls
class Solution:
    def maxDistance(self, position, m):
        position.sort()
        def can_place(distance):
            count = 1
            last = position[0]
            for i in range(1, len(position)):
                if position[i] - last >= distance:
                    count += 1
                    last = position[i]
                    if count >= m:
                        return True
            return False
        left = 1
        right = position[-1] - position[0]
        answer = 0
        while left <= right:
            mid = (left + right) // 2
            if can_place(mid):
                answer = mid
                left = mid + 1
            else:
                right = mid - 1
        return answer

# 1413. Minimum Value to Get Positive Step by Step Sum
class Solution:
    def minStartValue(self, nums):
        prefix = 0
        min_prefix = 0
        for num in nums:
            prefix += num
            min_prefix = min(min_prefix, prefix)
        return 1 - min_prefix
