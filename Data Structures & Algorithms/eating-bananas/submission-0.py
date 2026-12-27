from math import ceil

class Solution:

    def checkHours(self, piles: List[int], val:int)->int:
        n= len(piles)
        total=0
        for i in range(n):
            total += ceil(piles[i]/val)


        return total


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        ans = max(piles)
        low = 1
        high = max(piles)

        while( low <= high):
            mid = (low + high)//2

            reqHour = self.checkHours(piles,mid)
            if ( reqHour <= h):
                ans = mid
                high = mid-1
            else:
                low = mid +1

        return ans 


        