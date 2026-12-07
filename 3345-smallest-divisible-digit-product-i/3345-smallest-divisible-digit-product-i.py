class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        def digit_product(num: int) -> int:
            prod = 1
            for ch in str(num):
                prod *= int(ch)
            return prod

        x = n
        while True:
            if digit_product(x) % t == 0:
                return x
            x += 1