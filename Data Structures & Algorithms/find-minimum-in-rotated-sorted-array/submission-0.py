class Solution:
    def findMin(self, nums: List[int]) -> int:
        l =0
        ans=1000000
        n=len(nums)
        r= n-1

        while(l<=r):
            mid = (l+r)//2
            if(nums[l] <= nums[mid]):
                if( ans > nums[l]):
                    ans= nums[l]
                l=mid+1
            else:
                if( ans > nums[mid]):
                    ans= nums[mid]

                r=mid-1

        
        return ans
