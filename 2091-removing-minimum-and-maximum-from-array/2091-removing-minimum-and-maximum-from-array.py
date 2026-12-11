class Solution:
    def minimumDeletions(self, nums: list[int]) -> int:
        n = len(nums)
        min_idx = nums.index(min(nums))
        max_idx = nums.index(max(nums))

        left = min(min_idx, max_idx)
        right = max(min_idx, max_idx)

        front_only = right + 1
        back_only = n - left
        both_ends = (left + 1) + (n - right)

        return min(front_only, back_only, both_ends)