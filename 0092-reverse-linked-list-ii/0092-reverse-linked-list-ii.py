# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        # Create a dummy node to handle reversal
        # starting from the head.
        dummy = ListNode(0, head)

        # Find the node immediately before left.
        leftPrev = dummy

        for i in range(left - 1):
            leftPrev = leftPrev.next

        # Start reversing from position left.
        current = leftPrev.next
        prev = None

        # Reverse exactly the required number of nodes.
        for i in range(right - left + 1):

            # Save the next node before changing the link.
            nextNode = current.next

            # Reverse the current node's connection.
            current.next = prev

            # Move prev to the newly reversed node.
            prev = current

            # Move current to the next unprocessed node.
            current = nextNode

        # Connect the tail of the reversed portion
        # to the remaining linked list.
        leftPrev.next.next = current

        # Connect the preceding node to the new
        # head of the reversed portion.
        leftPrev.next = prev

        # Return the potentially updated head.
        return dummy.next