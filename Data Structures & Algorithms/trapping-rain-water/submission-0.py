class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)
        arr=height
        lmax=rmax=total=l=0
        r=n-1
        while(l < r):
            if arr[l] <=arr[r]:
                if lmax > arr[l]:
                    total += lmax - arr[l]
                else:
                    lmax=arr[l]
                l +=1
            else:
                if rmax > arr[r]:
                    total += rmax -arr[r]
                else:
                    rmax = arr[r]
                r=r-1


        
        return total


        