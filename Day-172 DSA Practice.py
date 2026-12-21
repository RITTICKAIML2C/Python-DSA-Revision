# 1910. Remove All Occurrences of a Substring
class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        stack = []
        m = len(part)
        for char in s:
            stack.append(char)
            if len(stack) >= m:
                if "".join(stack[-m:]) == part:
                    del stack[-m:]
        return "".join(stack)

# 1921. Eliminate Maximum Number of Monsters
class Solution:
    def eliminateMaximum(self, dist, speed):
        arrival = [
            (d + s - 1) // s
            for d, s in zip(dist, speed)
        ]
        arrival.sort()
        for minute, time in enumerate(arrival):
            if time <= minute:
                return minute
        return len(arrival)



