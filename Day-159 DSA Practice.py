# 1482. Minimum Number of Days to Make m Bouquets
class Solution:
    def minDays(self, bloomDay, m, k):
        n = len(bloomDay)
        if m * k > n:
            return -1
        def can_make(day):
            bouquets = 0
            flowers = 0
            for bloom in bloomDay:
                if bloom <= day:
                    flowers += 1
                    if flowers == k:
                        bouquets += 1
                        flowers = 0
                else:
                    flowers = 0
            return bouquets >= m
        left = min(bloomDay)
        right = max(bloomDay)
        answer = -1
        while left <= right:
            mid = (left + right) // 2
            if can_make(mid):
                answer = mid
                right = mid - 1
            else:
                left = mid + 1
        return answer

# 1380. Lucky Numbers in a Matrix
class Solution:
    def luckyNumbers(self, matrix):
        row_mins = [min(row) for row in matrix]
        col_maxs = [
            max(matrix[i][j] for i in range(len(matrix)))
            for j in range(len(matrix[0]))
        ]
        result = []
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == row_mins[i] == col_maxs[j]:
                    result.append(matrix[i][j])
        return result

  
