class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        answer = [1] * n

        # Calculate left products
        left = 1
        for i in range(n):
            answer[i] = left
            left *= nums[i]

        # Calculate right products and multiply
        right = 1
        for i in range(n-1, -1, -1):
            answer[i] *= right
            right *= nums[i]

        return answer

# Example usage:
if __name__ == "__main__":
    nums1 = [1,2,3,4]
    print(Solution().productExceptSelf(nums1))  # Output: [24,12,8,6]

    nums2 = [-1,1,0,-3,3]
    print(Solution().productExceptSelf(nums2))  # Output: [0,0,9,0,0] 