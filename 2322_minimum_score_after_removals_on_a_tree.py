from collections import defaultdict

class Solution:
    def minimumScore(self, nums, edges):
        n = len(nums)
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)
        
        # DFS to compute subtree XORs and parent/child relationships
        parent = [-1] * n
        subtree_xor = [0] * n
        in_time = [0] * n
        out_time = [0] * n
        time = [0]
        
        def dfs(u, p):
            parent[u] = p
            subtree_xor[u] = nums[u]
            time[0] += 1
            in_time[u] = time[0]
            for v in tree[u]:
                if v == p:
                    continue
                dfs(v, u)
                subtree_xor[u] ^= subtree_xor[v]
            time[0] += 1
            out_time[u] = time[0]
        
        dfs(0, -1)
        total_xor = subtree_xor[0]
        
        # For each edge, store the child node (the one further from root)
        edge_nodes = []
        for u, v in edges:
            if parent[v] == u:
                edge_nodes.append(v)
            else:
                edge_nodes.append(u)
        
        min_score = float('inf')
        # Try all pairs of edges
        for i in range(n-1):
            for j in range(i+1, n-1):
                a, b = edge_nodes[i], edge_nodes[j]
                # Check if one is in the subtree of the other
                def is_ancestor(u, v):
                    return in_time[u] <= in_time[v] and out_time[v] <= out_time[u]
                
                if is_ancestor(a, b):
                    # b is in a's subtree
                    x = subtree_xor[b]
                    y = subtree_xor[a] ^ subtree_xor[b]
                    z = total_xor ^ subtree_xor[a]
                elif is_ancestor(b, a):
                    # a is in b's subtree
                    x = subtree_xor[a]
                    y = subtree_xor[b] ^ subtree_xor[a]
                    z = total_xor ^ subtree_xor[b]
                else:
                    # Disjoint subtrees
                    x = subtree_xor[a]
                    y = subtree_xor[b]
                    z = total_xor ^ subtree_xor[a] ^ subtree_xor[b]
                vals = [x, y, z]
                min_score = min(min_score, max(vals) - min(vals))
        return min_score

    def searchRange(self, nums, target):
        def find_left():
            left, right = 0, len(nums) - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return left

        def find_right():
            left, right = 0, len(nums) - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] <= target:
                    left = mid + 1
                else:
                    right = mid - 1
            return right

        left, right = find_left(), find_right()
        if left <= right and right < len(nums) and nums[left] == target and nums[right] == target:
            return [left, right]
        return [-1, -1]

# Example usage:
if __name__ == "__main__":
    nums1 = [1,5,5,4,11]
    edges1 = [[0,1],[1,2],[1,3],[3,4]]
    print(Solution().minimumScore(nums1, edges1))  # Output: 9

    nums2 = [5,5,2,4,4,2]
    edges2 = [[0,1],[1,2],[5,2],[4,3],[1,3]]
    print(Solution().minimumScore(nums2, edges2))  # Output: 0 