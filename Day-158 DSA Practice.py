# 1389. Create Target Array in the Given Order
class Solution:
    def createTargetArray(self, nums, index):
        target = []
        for i in range(len(nums)):
            target.insert(index[i], nums[i])
        return target


# 1673. Find the Most Competitive Subsequence
class Solution:
    def mostCompetitive(self, nums, k):
        stack = []
        remove = len(nums) - k
        for num in nums:
            while stack and remove > 0 and stack[-1] > num:
                stack.pop()
                remove -= 1
            stack.append(num)
        return stack[:k]
