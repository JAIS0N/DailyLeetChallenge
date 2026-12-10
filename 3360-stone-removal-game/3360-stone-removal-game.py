class Solution:
    def canAliceWin(self, n: int) -> bool:
        remove = 10
        alice_turn = True

        while n >= remove:
            n -= remove
            remove -= 1
            alice_turn = not alice_turn

        # Loop ends when `alice_turn` cannot move.
        # If it's Bob's turn (`not alice_turn`), Alice just moved and wins.
        return not alice_turn