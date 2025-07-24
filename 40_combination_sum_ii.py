class Solution:
    def combinationSum2(self, candidates, target):
        candidates.sort()
        res = []
        def backtrack(start, path, total):
            if total == target:
                res.append(path[:])
                return
            if total > target:
                return
            prev = -1
            for i in range(start, len(candidates)):
                if candidates[i] == prev:
                    continue
                path.append(candidates[i])
                backtrack(i+1, path, total + candidates[i])
                path.pop()
                prev = candidates[i]
        backtrack(0, [], 0)
        return res

# Example usage:
if __name__ == "__main__":
    print(Solution().combinationSum2([10,1,2,7,6,1,5], 8))
    # Output: [[1,1,6],[1,2,5],[1,7],[2,6]]
    print(Solution().combinationSum2([2,5,2,1,2], 5))
    # Output: [[1,2,2],[5]] 