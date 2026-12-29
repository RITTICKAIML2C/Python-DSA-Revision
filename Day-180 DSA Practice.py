class Solution:
    def minMovesToSeat(self, seats, students):
        seats.sort()
        students.sort()

        moves = 0

        for seat, student in zip(seats, students):
            moves += abs(seat - student)

        return moves



class Solution:
    def countMaxOrSubsets(self, nums):
        maximum_or = 0

        for num in nums:
            maximum_or |= num

        count = 0

        def backtrack(index, current_or):
            nonlocal count

            if index == len(nums):
                if current_or == maximum_or:
                    count += 1
                return

            # Include current element
            backtrack(index + 1, current_or | nums[index])

            # Exclude current element
            backtrack(index + 1, current_or)

        backtrack(0, 0)

        return count
