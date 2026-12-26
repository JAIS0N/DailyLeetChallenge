

class TextEditor:

    def __init__(self):
        # Store characters before the cursor
        # in their original order.
        self.left = []

        # Store characters after the cursor
        # in reverse order.
        self.right = []

    def addText(self, text: str) -> None:
        # Insert each character before the cursor.
        for char in text:
            self.left.append(char)

    def deleteText(self, k: int) -> int:
        # Determine how many characters can be deleted.
        deleted = min(k, len(self.left))

        # Remove characters immediately before the cursor.
        for i in range(deleted):
            self.left.pop()

        # Return the actual number of deleted characters.
        return deleted

    def cursorLeft(self, k: int) -> str:
        # Determine how many positions I can move left.
        moves = min(k, len(self.left))

        # Transfer characters from left to right.
        for i in range(moves):
            char = self.left.pop()
            self.right.append(char)

        # Return at most 10 characters before the cursor.
        return "".join(self.left[-10:])

    def cursorRight(self, k: int) -> str:
        # Determine how many positions I can move right.
        moves = min(k, len(self.right))

        # Transfer characters from right to left.
        for i in range(moves):
            char = self.right.pop()
            self.left.append(char)

        # Return at most 10 characters before the cursor.
        return "".join(self.left[-10:])


# Your TextEditor object will be instantiated and called as such:
# obj = TextEditor()
# obj.addText(text)
# param_2 = obj.deleteText(k)
# param_3 = obj.cursorLeft(k)
# param_4 = obj.cursorRight(k)