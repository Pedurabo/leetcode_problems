class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head

        # Compute the length and get the tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1

        k = k % length
        if k == 0:
            return head

        # Make it a circle
        tail.next = head

        # Find new tail: (length - k - 1)th node
        steps_to_new_tail = length - k - 1
        new_tail = head
        for _ in range(steps_to_new_tail):
            new_tail = new_tail.next

        # New head is next of new tail
        new_head = new_tail.next
        new_tail.next = None

        return new_head

# Helper functions for testing

def list_to_linkedlist(lst):
    dummy = ListNode(0)
    curr = dummy
    for val in lst:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next

def linkedlist_to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result

# Example usage:
if __name__ == "__main__":
    head1 = list_to_linkedlist([1,2,3,4,5])
    res1 = Solution().rotateRight(head1, 2)
    print(linkedlist_to_list(res1))  # Output: [4,5,1,2,3]

    head2 = list_to_linkedlist([0,1,2])
    res2 = Solution().rotateRight(head2, 4)
    print(linkedlist_to_list(res2))  # Output: [2,0,1] 