class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        suff_cost = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suff_cost[i] = suff_cost[i + 1] + cost[i]

        # dp[i] = min cost to divide nums[i:] assuming nums[i:] starts as the 1st subarray of this suffix
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            best = float("inf")
            for j in range(i + 1, n + 1):
                first_sub_cost = (pref_nums[j] + k) * (pref_cost[j] - pref_cost[i])
                rest_cost = dp[j] + k * suff_cost[j]
                total = first_sub_cost + rest_cost
                if total < best:
                    best = total
            dp[i] = best

        return dp[0]