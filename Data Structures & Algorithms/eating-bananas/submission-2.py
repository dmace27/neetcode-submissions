class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def test_speed(speed: int) -> Bool:
            hours = 0
            for pile in piles:
                hours += (pile + speed - 1) // speed
            
            if hours <= h:
                return True
            else:
                return False
        
        left, right = 1, max(piles)
        ans = right
        while left <= right:
            mid = (left + right) // 2

            # store the answer and try to go lower
            if test_speed(mid):
                ans = mid
                right = mid - 1
            else:
                left = mid + 1
        
        return ans