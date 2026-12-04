class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1
        seen = set()

        while left <= right:

            if nums[left] == nums[right]:
                return nums[left]
            elif nums[left] in seen:
                return nums[left]
            elif nums[right] in seen:
                return nums[right]
            else:
                seen.add(nums[left])
                seen.add(nums[right])
            left += 1
            right -= 1