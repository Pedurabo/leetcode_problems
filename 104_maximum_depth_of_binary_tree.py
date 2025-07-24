class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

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
    root1 = list_to_tree([3,9,20,None,None,15,7])
    print(Solution().maxDepth(root1))  # Output: 3

    root2 = list_to_tree([1,None,2])
    print(Solution().maxDepth(root2))  # Output: 2 