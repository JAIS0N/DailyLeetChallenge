class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # Check if s is already a subsequence of t (0 replacements)
        j = 0
        for ch in t:
            if j < n and s[j] == ch:
                j += 1
        if j == n:
            return True

        # prefix_end[i]: earliest index in t where s[i - 1] can be matched
        prefix_end = [m] * n
        prefix_end[0] = -1
        t_idx = 0
        for i in range(1, n):
            target = s[i - 1]
            while t_idx < m and t[t_idx] != target:
                t_idx += 1
            if t_idx == m:
                break
            prefix_end[i] = t_idx
            t_idx += 1

        # suffix_start[i]: latest index in t where s[i + 1] can be matched
        suffix_start = [-1] * n
        suffix_start[n - 1] = m
        t_idx = m - 1
        for i in range(n - 2, -1, -1):
            target = s[i + 1]
            while t_idx >= 0 and t[t_idx] != target:
                t_idx -= 1
            if t_idx < 0:
                break
            suffix_start[i] = t_idx
            t_idx -= 1

        # Try replacing s[i] with a wildcard character
        for i in range(n):
            if prefix_end[i] == m or suffix_start[i] == -1:
                continue

            left_slot = 0 if i == 0 else prefix_end[i] + 1
            right_slot = m - 1 if i == n - 1 else suffix_start[i] - 1

            if left_slot <= right_slot:
                return True

        return False