class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        stack = []

        for bulb in bulbs:

            if bulb in stack:
                stack.remove(bulb)
            else:
                stack.append(bulb)

        return sorted(stack)
        