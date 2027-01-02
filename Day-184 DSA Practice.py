# 2089. Find Target Indices After Sorting Array
class Solution:
    def targetIndices(self, nums, target):
        nums.sort()
        result = []
        for i, num in enumerate(nums):
            if num == target:
                result.append(i)
        return result


# 2090. K Radius Subarray Averages
class Solution:
    def getAverages(self, nums, k):
        n = len(nums)
        result = [-1] * n

        window_size = 2 * k + 1

        if window_size > n:
            return result

        window_sum = sum(nums[:window_size])

        result[k] = window_sum // window_size

        for i in range(window_size, n):
            window_sum += nums[i] - nums[i - window_size]

            center = i - k
            result[center] = window_sum // window_size

        return result
