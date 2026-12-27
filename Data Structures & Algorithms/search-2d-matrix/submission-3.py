class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        rowleft, rowright = 0, len(matrix) - 1

        while rowleft <= rowright:
            mid_row = (rowleft + rowright) // 2
            mid_top = matrix[mid_row][-1]
            mid_bottom = matrix[mid_row][0]

            if mid_bottom <= target <= mid_top:
                colleft, colright = 0, len(matrix[mid_row]) - 1
                while colleft <= colright:
                    mid = (colleft + colright) // 2

                    if target == matrix[mid_row][mid]:
                        return True
                    elif target > matrix[mid_row][mid]:
                        colleft = mid + 1
                    else:
                        colright = mid - 1
                return False
            
            elif target > mid_top:
                rowleft = mid_row + 1
            else:
                rowright = mid_row - 1

        
        return False