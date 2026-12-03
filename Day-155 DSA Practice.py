# 1408. String Matching in an Array
class Solution:
    def stringMatching(self, words):
        result = []
        for word in words:
            for other in words:
                if word != other and word in other:
                    result.append(word)
                    break
        return result

# 2101. Detonate the Maximum Bombs
class Solution:
    def maximumDetonation(self, bombs):
        n = len(bombs)
        graph = [[] for _ in range(n)]
        for i in range(n):
            x1, y1, r = bombs[i]
            for j in range(n):
                if i == j:
                    continue
                x2, y2, _ = bombs[j]
                distance_squared = (
                    (x1 - x2) ** 2 +
                    (y1 - y2) ** 2
                )
                if distance_squared <= r * r:
                    graph[i].append(j)
        def dfs(node, visited):
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor, visited)
            return len(visited)
        answer = 0
        for i in range(n):
            answer = max(answer, dfs(i, set()))
        return answer
      
