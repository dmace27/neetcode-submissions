class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        left, right = 0, len(nums) - 1
        # look for rotation
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < nums[mid - 1]:
                break
            elif nums[mid] >= nums[0]:
                left = mid + 1
            else:
                right = mid - 1

        return min(nums[mid], nums[0])