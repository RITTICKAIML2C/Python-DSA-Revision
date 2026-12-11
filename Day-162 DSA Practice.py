# 1051. Height Checker
class Solution:
    def heightChecker(self, heights):
        expected = sorted(heights)
        count = 0
        for i in range(len(heights)):
            if heights[i] != expected[i]:
                count += 1
        return count

# 2305. Fair Distribution of Cookies
class Solution:
    def distributeCookies(self, cookies, k):
        cookies.sort(reverse=True)
        children = [0] * k
        best = sum(cookies)
        def backtrack(i):
            nonlocal best
            if i == len(cookies):
                best = min(best, max(children))
                return
            if max(children) >= best:
                return
            seen = set()
            for j in range(k):
                if children[j] in seen:
                    continue
                seen.add(children[j])
                children[j] += cookies[i]
                backtrack(i + 1)
                children[j] -= cookies[i]
                if children[j] == 0:
                    break
        backtrack(0)
        return best
      
