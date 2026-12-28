class Solution:
    def canJump(self, nums: list[int]) -> bool:
    
        maxReach = 0

        for i in range(len(nums)):

            # Current index is unreachable
            if i > maxReach:
                return False

            # Update the farthest reachable index
            maxReach = max(maxReach, i + nums[i])

            # Check if we can reach the last index
            if maxReach >= len(nums) - 1:
                return True

        return False