# Two pointers: overwrite duplicates with the next distinct value.
# Time: O(n), Space: O(1).

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        slowmarker = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[slowmarker - 1]:
                nums[slowmarker] = nums[i]
                slowmarker += 1

        return slowmarker