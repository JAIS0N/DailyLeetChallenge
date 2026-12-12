class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = 0  # Largest absolute value
        m2 = 0  # Second-largest absolute value

        for x in nums:
            val = abs(x)
            if val >= m1:
                m2 = m1
                m1 = val
            elif val > m2:
                m2 = val

        return 100_000 * m1 * m2