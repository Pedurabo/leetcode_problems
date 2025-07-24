class Solution:
    def minSubArrayLen(self, target, nums):
        n = len(nums)
        left = 0
        curr_sum = 0
        min_len = float('inf')

        for right in range(n):
            curr_sum += nums[right]
            while curr_sum >= target:
                min_len = min(min_len, right - left + 1)
                curr_sum -= nums[left]
                left += 1

        return 0 if min_len == float('inf') else min_len

# Example usage:
if __name__ == "__main__":
    print(Solution().minSubArrayLen(7, [2,3,1,2,4,3]))  # Output: 2
    print(Solution().minSubArrayLen(4, [1,4,4]))        # Output: 1
    print(Solution().minSubArrayLen(11, [1,1,1,1,1,1,1,1]))  # Output: 0 