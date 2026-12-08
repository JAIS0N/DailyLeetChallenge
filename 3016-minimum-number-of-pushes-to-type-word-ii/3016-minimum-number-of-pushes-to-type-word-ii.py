class Solution:
    def minimumPushes(self, word: str) -> int:
        freqs = sorted(Counter(word).values(), reverse=True)
        total_pushes = 0

        for idx, freq in enumerate(freqs):
            pushes = (idx // 8) + 1
            total_pushes += freq * pushes

        return total_pushes
        