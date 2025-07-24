class Solution:
    def search(self, nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            # Left half is sorted
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            # Right half is sorted
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1

# Example usage:
if __name__ == "__main__":
    print(Solution().search([4,5,6,7,0,1,2], 0))  # Output: 4
    print(Solution().search([4,5,6,7,0,1,2], 3))  # Output: -1
    print(Solution().search([1], 0))              # Output: -1 