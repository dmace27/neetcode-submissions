class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            
            # if target is above mid
            elif nums[mid] < target:
                left = mid + 1
                continue

            # if target is below mid
            else:
                right = mid - 1
                continue

        return -1