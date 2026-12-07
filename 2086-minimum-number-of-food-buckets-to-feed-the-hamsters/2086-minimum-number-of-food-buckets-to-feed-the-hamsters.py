class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        s = list(hamsters)
        buckets = 0

        for i in range(n):
            if s[i] != "H":
                continue

            # Already fed by a bucket to the left
            if i > 0 and s[i - 1] == "B":
                continue

            # Greedily place on the right so it can also feed index i + 2
            if i + 1 < n and s[i + 1] == ".":
                s[i + 1] = "B"
                buckets += 1
            # Otherwise place on the left
            elif i > 0 and s[i - 1] == ".":
                s[i - 1] = "B"
                buckets += 1
            else:
                return -1

        return buckets
        