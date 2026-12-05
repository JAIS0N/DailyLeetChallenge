class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        digits = "123456789"
        result: list[int] = []

        # length from 2 up to 9
        for length in range(2, 10):
            # start index such that start + length <= 9
            for start in range(0, 10 - length):
                num = int(digits[start : start + length])
                if low <= num <= high:
                    result.append(num)

        return result
        