class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root):
        if not root:
            return None
        # Swap left and right
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root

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

# Helper function to convert a tree to a list (level order)
def tree_to_list(root):
    from collections import deque
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()
    return result

# Example usage:
if __name__ == "__main__":
    root1 = list_to_tree([4,2,7,1,3,6,9])
    inv1 = Solution().invertTree(root1)
    print(tree_to_list(inv1))  # Output: [4,7,2,9,6,3,1]

    root2 = list_to_tree([2,1,3])
    inv2 = Solution().invertTree(root2)
    print(tree_to_list(inv2))  # Output: [2,3,1]

    root3 = list_to_tree([])
    inv3 = Solution().invertTree(root3)
    print(tree_to_list(inv3))  # Output: [] 