class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def digit_lengths(s: str, start: int) -> list[tuple[int, int]]:
            # Returns list of (interpreted_value, next_index)
            res: list[tuple[int, int]] = []
            # 1-digit
            d1 = int(s[start])
            res.append((d1, start + 1))
            if start + 1 < len(s) and s[start + 1].isdigit():
                d2 = int(s[start + 1])
                res.append((int(s[start : start + 2]), start + 2))
                res.append((d1 + d2, start + 2))
                if start + 2 < len(s) and s[start + 2].isdigit():
                    d3 = int(s[start + 2])
                    res.append((int(s[start : start + 3]), start + 3))
                    res.append((int(s[start : start + 2]) + d3, start + 3))
                    res.append((d1 + int(s[start + 1 : start + 3]), start + 3))
                    res.append((d1 + d2 + d3, start + 3))
            return res

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit():
                for val, ni in digit_lengths(s1, i):
                    if dfs(ni, j, diff + val):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                for val, nj in digit_lengths(s2, j):
                    if dfs(i, nj, diff - val):
                        return True
                return False

            if diff == 0:
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False

            if diff > 0:
                return j < n2 and dfs(i, j + 1, diff - 1)

            return i < n1 and dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)