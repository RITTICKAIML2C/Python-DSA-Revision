# 1941. Check if All Characters Have Equal Number of Occurrences
from collections import Counter
class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        counts = Counter(s)
        return len(set(counts.values())) == 1


# 1963. Minimum Number of Swaps to Make the String Balanced
class Solution:
    def minSwaps(self, s: str) -> int:
        balance = 0
        max_imbalance = 0
        for char in s:
            if char == '[':
                balance += 1
            else:
                balance -= 1
            max_imbalance = max(max_imbalance, -balance)
        return (max_imbalance + 1) // 2
