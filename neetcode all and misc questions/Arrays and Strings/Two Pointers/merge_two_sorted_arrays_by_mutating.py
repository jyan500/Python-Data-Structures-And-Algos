class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.

        Since there's zeroes in the back which are free to overwrite, you can start comparing
        the largest valued elements first, rather than the smallest valued elements
        If there are still smaller valued elements at the end (if one list's values are completely greater than the other), then you would need to overwrite the last remaining spots in the longer array
        """
        i = m + n - 1
        m -= 1
        n -= 1
        while (m >= 0 and n >= 0):
            if nums1[m] > nums2[n]:
                nums1[i] = nums1[m] 
                m -= 1
            else:
                nums1[i] = nums2[n]
                n -= 1
            i -= 1
        while n >= 0:
            nums1[n] = nums2[n]
            n -= 1 
        return nums1
                

            
            

        