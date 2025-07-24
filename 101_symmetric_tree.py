class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root):
        def is_mirror(left, right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            if left.val != right.val:
                return False
            return is_mirror(left.left, right.right) and is_mirror(left.right, right.left)
        return is_mirror(root.left, root.right) if root else True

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
    root1 = list_to_tree([1,2,2,3,4,4,3])
    print(Solution().isSymmetric(root1))  # Output: True

    root2 = list_to_tree([1,2,2,None,3,None,3])
    print(Solution().isSymmetric(root2))  # Output: False 