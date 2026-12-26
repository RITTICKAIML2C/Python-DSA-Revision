# 2000. Reverse Prefix of Word
class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        index = word.find(ch)
        if index == -1:
            return word
        return word[:index + 1][::-1] + word[index + 1:]

# 2009. Minimum Number of Operations to Make Array Continuous
class Solution:
    def minOperations(self, nums):
        n = len(nums)
        unique = sorted(set(nums))
        answer = n
        right = 0
        for left in range(len(unique)):
            while right < len(unique) and unique[right] < unique[left] + n:
                right += 1
            kept = right - left
            answer = min(answer, n - kept)
        return answer
