class Solution:
    def countVowelSubstrings(self, word):
        vowels = set("aeiou")
        result = 0

        for i in range(len(word)):
            seen = set()

            for j in range(i, len(word)):
                if word[j] not in vowels:
                    break

                seen.add(word[j])

                if len(seen) == 5:
                    result += 1

        return result




class Solution:
    def minimizedMaximum(self, n, quantities):
        left = 1
        right = max(quantities)

        while left < right:
            mid = (left + right) // 2

            stores_needed = 0

            for quantity in quantities:
                stores_needed += (
                    quantity + mid - 1
                ) // mid

            if stores_needed <= n:
                right = mid
            else:
                left = mid + 1

        return left
