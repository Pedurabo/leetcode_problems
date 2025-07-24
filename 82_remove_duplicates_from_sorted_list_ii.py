class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head):
        dummy = ListNode(0, head)
        prev = dummy
        current = head

        while current:
            # Check if current is the start of duplicates
            if current.next and current.val == current.next.val:
                # Skip all nodes with current.val
                while current.next and current.val == current.next.val:
                    current = current.next
                prev.next = current.next
            else:
                prev = prev.next
            current = current.next

        return dummy.next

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
    head1 = list_to_linkedlist([1,2,3,3,4,4,5])
    res1 = Solution().deleteDuplicates(head1)
    print(linkedlist_to_list(res1))  # Output: [1,2,5]

    head2 = list_to_linkedlist([1,1,1,2,3])
    res2 = Solution().deleteDuplicates(head2)
    print(linkedlist_to_list(res2))  # Output: [2,3] 