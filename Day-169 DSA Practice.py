# 1827. Minimum Operations to Make the Array Increasing
class Solution:
    def minOperations(self, nums):
        operations = 0
        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                required = nums[i - 1] + 1
                operations += required - nums[i]
                nums[i] = required
        return operations

# 1833. Maximum Ice Cream Bars
class Solution:
    def maxIceCream(self, costs, coins):
        costs.sort()
        count = 0
        for cost in costs:
            if cost > coins:
                break
            coins -= cost
            count += 1
        return count
