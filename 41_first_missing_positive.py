class Solution:
    def firstMissingPositive(self, nums):
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i]-1] != nums[i]:
                correct_idx = nums[i] - 1
                nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1

# Example usage:
if __name__ == "__main__":
    print(Solution().firstMissingPositive([1,2,0]))        # Output: 3
    print(Solution().firstMissingPositive([3,4,-1,1]))     # Output: 2
    print(Solution().firstMissingPositive([7,8,9,11,12]))  # Output: 1 