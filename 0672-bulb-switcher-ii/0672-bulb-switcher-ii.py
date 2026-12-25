class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        
        # The first three bulbs determine all remaining bulbs.
        n = min(n, 3)

        # Store unique reachable bulb configurations.
        configurations = set()

        # Enumerate all 2^4 = 16 button parity combinations.
        for mask in range(16):

            # Extract whether each button is pressed
            # an odd (1) or even (0) number of times.
            button1 = (mask >> 0) & 1
            button2 = (mask >> 1) & 1
            button3 = (mask >> 2) & 1
            button4 = (mask >> 3) & 1

            # Calculate the minimum presses required
            # to achieve this button parity combination.
            count = button1 + button2 + button3 + button4

            # Skip combinations that require too many presses.
            if count > presses:
                continue

            # Extra presses must occur in pairs so that
            # the final button parities remain unchanged.
            if (presses - count) % 2 != 0:
                continue

            # Bulb 1 is affected by buttons 1, 3, and 4.
            bulb1 = 1 ^ button1 ^ button3 ^ button4

            # Bulb 2 is affected by buttons 1 and 2.
            bulb2 = 1 ^ button1 ^ button2

            # Bulb 3 is affected by buttons 1 and 3.
            bulb3 = 1 ^ button1 ^ button3

            # Store only the bulbs that actually exist.
            configuration = (bulb1, bulb2, bulb3)[:n]

            # Eliminate duplicate final configurations.
            configurations.add(configuration)

        # Return the total number of unique configurations.
        return len(configurations)