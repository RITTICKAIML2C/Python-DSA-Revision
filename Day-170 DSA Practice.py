# 1859. Sorting the Sentence
class Solution:
    def sortSentence(self, s):
        words = s.split()
        result = [""] * len(words)
        for word in words:
            position = int(word[-1]) - 1
            result[position] = word[:-1]
        return " ".join(result)

# 1877. Minimize Maximum Pair Sum in Array
class Solution:
    def minPairSum(self, nums):
        nums.sort()
        left = 0
        right = len(nums) - 1
        answer = 0
        while left < right:
            answer = max(
                answer,
                nums[left] + nums[right]
            )
            left += 1
            right -= 1
        return answer
      
