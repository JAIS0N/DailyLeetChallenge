class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest arithmetic subarray ending at index i
        # with common difference left_diff[i]
        left = [1] * n
        left_diff: List[int | None] = [None] * n

        ans = 2
        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            if i >= 2 and left_diff[i - 1] == d:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
            left_diff[i] = d

            # No replacement or extend right by 1 (if i + 1 exists)
            ans = max(ans, left[i])
            if i + 1 < n:
                ans = max(ans, left[i] + 1)

        # right[i]: length of longest arithmetic subarray starting at index i
        # with common difference right_diff[i]
        right = [1] * n
        right_diff: List[int | None] = [None] * n

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            if i + 2 < n and right_diff[i + 1] == d:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
            right_diff[i] = d

            # No replacement or extend left by 1 (if i - 1 exists)
            ans = max(ans, right[i])
            if i - 1 >= 0:
                ans = max(ans, right[i] + 1)

        # Try replacing nums[i] as a bridge between i - 1 and i + 1
        for i in range(1, n - 1):
            span = nums[i + 1] - nums[i - 1]
            if span % 2 == 0:
                d = span // 2
                if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d:
                    l_len = left[i - 1]
                else:
                    l_len = 1

                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    r_len = right[i + 1]
                else:
                    r_len = 1

                ans = max(ans, l_len + r_len + 1)

        return ans
        