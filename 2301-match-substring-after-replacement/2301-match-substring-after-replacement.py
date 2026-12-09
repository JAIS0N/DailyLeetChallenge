class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        can_map: dict[str, set[str]] = defaultdict(set)
        for old_ch, new_ch in mappings:
            can_map[old_ch].add(new_ch)

        for start in range(n - m + 1):
            matched = True
            for offset in range(m):
                src = sub[offset]
                target = s[start + offset]
                if src != target and target not in can_map[src]:
                    matched = False
                    break
            if matched:
                return True

        return False
        