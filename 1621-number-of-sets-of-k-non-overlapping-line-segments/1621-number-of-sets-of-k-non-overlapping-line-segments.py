class Solution:
    def numberOfSets(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        free = [0] * (k + 1)
        active = [0] * (k + 1)

        # At point 0: we can stay free (0 completed) or start a segment here (active)
        free[0] = 1
        active[0] = 1

        for _ in range(1, n):
            next_free = free[:]
            next_active = active[:]

            for r in range(k + 1):
                # Start a new segment at the current point while free
                next_active[r] = (next_active[r] + free[r]) % MOD

                # Close an active segment at the current point (length >= 2 guaranteed since index >= 1)
                if r + 1 <= k:
                    next_free[r + 1] = (next_free[r + 1] + active[r]) % MOD
                    next_active[r + 1] = (next_active[r + 1] + active[r]) % MOD

            free, active = next_free, next_active

        return free[k]
