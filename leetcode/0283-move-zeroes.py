# LeetCode 283 — Move Zeroes
# Difficulty: Easy
# Pattern: Two Pointers
# Time: O(n)
# Space: O(1)

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        ind_zero = 0
        ind_num = 0

        while ind_num < len(nums):
            if ind_num > ind_zero:
                nums[ind_zero] = nums[ind_num]
                nums[ind_num] = 0
            if nums[ind_zero] != 0:
                ind_zero += 1
            ind_num += 1
