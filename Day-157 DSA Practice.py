# 1662. Check If Two String Arrays are Equivalent
class Solution:
    def arrayStringsAreEqual(self, word1, word2):
        return ''.join(word1) == ''.join(word2)

# 1529. Minimum Suffix Flips
class Solution:
    def minFlips(self, target):
        flips = 0
        current = '0'
        for bit in target:
            if bit != current:
                flips += 1
                current = bit
        return flips   
