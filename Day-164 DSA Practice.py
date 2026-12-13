# 1626. Best Team With No Conflicts
class Solution:
    def bestTeamScore(self, scores, ages):
        players = sorted(zip(ages, scores))
        n = len(players)
        dp = [0] * n
        for i in range(n):
            age_i, score_i = players[i]
            dp[i] = score_i
            for j in range(i):
                age_j, score_j = players[j]
                if score_j <= score_i:
                    dp[i] = max(
                        dp[i],
                        dp[j] + score_i
                    )
        return max(dp)
