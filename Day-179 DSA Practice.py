# 2022. Convert 1D Array Into 2D Array
class Solution:
    def construct2DArray(self, original, m, n):
        if len(original) != m * n:
            return []

        return [
            original[i * n:(i + 1) * n]
            for i in range(m)
        ]

# 2024. Maximize the Confusion of an Exam
class Solution:
    def maxConsecutiveAnswers(self, answerKey, k):
        def longest(target):
            left = 0
            changes = 0
            best = 0

            for right in range(len(answerKey)):
                if answerKey[right] != target:
                    changes += 1

                while changes > k:
                    if answerKey[left] != target:
                        changes -= 1
                    left += 1

                best = max(best, right - left + 1)

            return best

        return max(longest("T"), longest("F")) 
