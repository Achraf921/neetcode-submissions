class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        pt = 0
        i = m
        while pt<n:
            nums1[i] = nums2[pt]
            i+=1
            pt+=1
        nums1.sort()
