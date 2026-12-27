class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        find_row=-1
        rows=len(matrix)
        for i in range(rows):
            if (matrix[i][0]==target):
                return True
            elif (matrix[i][0] < target):
                find_row += 1
            else:
                break

        #print(find_row)

        nn = len(matrix[0])

        l =0
        r = nn-1
        
        while( l <= r ):
            mid = (l+r)//2
            if (matrix[find_row][mid] == target):
                return True
            elif(mid < target):
                l= mid+1
            else:
                r = mid-1
        

            
        return False 