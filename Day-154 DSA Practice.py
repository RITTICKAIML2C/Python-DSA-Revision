# 1748. Sum of Unique Elements
class Solution:
    def sumOfUnique(self, nums):
        from collections import Counter
        freq = Counter(nums)
        return sum(num for num, count in freq.items()
                   if count == 1)

# 1318. Minimum Flips to Make a OR b Equal to c
class Solution:
    def minFlips(self, a, b, c):
        flips = 0
        while a or b or c:
            bit_a = a & 1
            bit_b = b & 1
            bit_c = c & 1
            if bit_c == 1:
                if bit_a == 0 and bit_b == 0:
                    flips += 1
            else:
                flips += bit_a + bit_b
            a >>= 1
            b >>= 1
            c >>= 1
        return flips
      
