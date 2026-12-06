class Solution:
    def maxProduct(self, n: int) -> int:
        max1 = 0  # Largest digit seen so far
        max2 = 0  # Second-largest digit seen so far

        while n > 0:
            digit = n % 10
            if digit >= max1:
                max2 = max1
                max1 = digit
            elif digit > max2:
                max2 = digit
            n //= 10

        return max1 * max2