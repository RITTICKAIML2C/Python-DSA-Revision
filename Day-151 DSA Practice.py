#1913 Maximum Product Difference Between Two Pairs
class Solution:
      def maxProductDifference(self, nums):
          nums.sort()
          n = len(nums)
          return (
              nums[n - 1] * nums[n - 2]
              - nums[0] * nums[1]
          )

# 1466. Reorder Routes to Make All Paths Lead to the City Zero
class Solution:
    def minReorder(self, n, connections):
        graph = [[] for _ in range(n)]
        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))
        visited = [False] * n
        def dfs(city):
            visited[city] = True
            changes = 0
            for neighbor, cost in graph[city]:
                if not visited[neighbor]:
                    changes += cost
                    changes += dfs(neighbor)
            return changes
        return dfs(0)
