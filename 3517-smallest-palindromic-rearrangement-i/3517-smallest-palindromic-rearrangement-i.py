class Solution:
    def smallestPalindrome(self, s: str) -> str:
        counts = Counter(s)
        left_parts: list[str] = []
        mid = ""

        for code in range(ord("a"), ord("z") + 1):
            ch = chr(code)
            freq = counts[ch]
            if freq == 0:
                continue
            if freq % 2 == 1:
                mid = ch
            left_parts.append(ch * (freq // 2))

        left = "".join(left_parts)
        return left + mid + left[::-1]