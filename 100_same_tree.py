class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p, q):
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

# Helper function to build a tree from a list (level order)
def list_to_tree(lst):
    if not lst:
        return None
    nodes = [TreeNode(val) if val is not None else None for val in lst]
    kids = nodes[::-1]
    root = kids.pop()
    for node in nodes:
        if node:
            if kids: node.left = kids.pop()
            if kids: node.right = kids.pop()
    return root

# Example usage:
if __name__ == "__main__":
    p1 = list_to_tree([1,2,3])
    q1 = list_to_tree([1,2,3])
    print(Solution().isSameTree(p1, q1))  # Output: True

    p2 = list_to_tree([1,2])
    q2 = list_to_tree([1,None,2])
    print(Solution().isSameTree(p2, q2))  # Output: False

    p3 = list_to_tree([1,2,1])
    q3 = list_to_tree([1,1,2])
    print(Solution().isSameTree(p3, q3))  # Output: False 