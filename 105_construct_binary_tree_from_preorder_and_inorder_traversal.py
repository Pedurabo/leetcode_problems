class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder, inorder):
        if not preorder or not inorder:
            return None

        # Map value to its index in inorder for O(1) splits
        idx_map = {val: idx for idx, val in enumerate(inorder)}

        def helper(pre_left, pre_right, in_left, in_right):
            if pre_left > pre_right:
                return None
            root_val = preorder[pre_left]
            root = TreeNode(root_val)
            in_root_idx = idx_map[root_val]
            left_size = in_root_idx - in_left
            root.left = helper(pre_left+1, pre_left+left_size, in_left, in_root_idx-1)
            root.right = helper(pre_left+left_size+1, pre_right, in_root_idx+1, in_right)
            return root

        n = len(preorder)
        return helper(0, n-1, 0, n-1)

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
    preorder1 = [3,9,20,15,7]
    inorder1 = [9,3,15,20,7]
    root1 = Solution().buildTree(preorder1, inorder1)
    print(tree_to_list(root1))  # Output: [3,9,20,None,None,15,7]

    preorder2 = [-1]
    inorder2 = [-1]
    root2 = Solution().buildTree(preorder2, inorder2)
    print(tree_to_list(root2))  # Output: [-1] 