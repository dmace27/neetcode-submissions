class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        if not nums:
            return -1
        elif len(nums) == 1 and target == nums[0]:
            return 0
        elif len(nums) == 1 and target != nums[0]:
            return -1

        left, right = 0, len(nums) - 1
        # look for rotation
        while left <= right:
            mid = (left + right) // 2
            if target == nums[mid]:
                return mid
            if nums[mid] < nums[mid - 1] or mid == 0:
                break
            elif nums[mid] > nums[0]:
                left = mid + 1
            else:
                right = mid - 1
        
        if target == nums[0]:
            return 0
        elif target > nums[0] and mid != 0:
            left, right = 0, mid - 1
        else:
            left, right = mid, len(nums) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1

        return -1