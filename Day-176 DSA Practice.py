# 1991. Find the Middle Index in Array
class Solution:
    def findMiddleIndex(self, nums):
        total = sum(nums)
        left_sum = 0
        for i, num in enumerate(nums):
            right_sum = total - left_sum - num
            if left_sum == right_sum:
                return i
            left_sum += num
        return -1

# 2007. Find Original Array From Doubled Array
from collections import Counter
class Solution:
    def findOriginalArray(self, changed):
        if len(changed) % 2:
            return []
        count = Counter(changed)
        result = []
        for num in sorted(count):
            if count[num] == 0:
                continue
            if num == 0:
                if count[num] % 2 != 0:
                    return []
                pairs = count[num] // 2
                result.extend([0] * pairs)
                count[num] = 0
                continue
            if count[2 * num] < count[num]:
                return []
            result.extend([num] * count[num])
            count[2 * num] -= count[num]
            count[num] = 0
        return result
