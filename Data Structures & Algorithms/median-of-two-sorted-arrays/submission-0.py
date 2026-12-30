class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        if len(nums2) < len(nums1):
            nums1,nums2 = nums2,nums1
        
        m= len(nums1)
        n= len(nums2)

        low =0 
        high = m

        while( low <= high):
            partition1 = (low+high)//2
            partition2 = (m+n+1)//2 - partition1
            
            #maxLeft1 = float('-inf') if partition1 == 0 else nums1[partition1 - 1]

            l1 = float('-inf') if partition1 == 0 else nums1[partition1-1] 
            r1 = float('inf') if partition1 ==m else nums1[partition1]

            l2 = float('-inf') if partition2 ==0 else nums2[partition2-1]
            r2 = float('inf') if partition2 ==n else nums2[partition2]

            if l1 <= r2 and l2 <= r1:
                if (m + n) % 2 == 0:
                    return (max(l1, l2) +
                            min(r1, r2)) / 2

                else:
                    return max(l1, l2) 
            # Move left in nums1
            elif l1 > r2:
                high = partition1 - 1

            # Move right in nums1
            else:
                low = partition1 + 1

        return 0.0 

        