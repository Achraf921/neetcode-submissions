class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # we should be able to do this in O(n)
        # by bucketing the indices in an array by value and then computing the 
        # max delta within that array, in O(n)

        # helper
        def min_delta(arr):
            delta=float('+inf')
            for i in range(len(arr)):
                for j in range(len(arr)):
                    if i!=j:
                        diff = abs(arr[i]-arr[j])
                        if diff<delta: delta = diff
            return delta

        buckets = {}

        for i,num in enumerate(nums):
            if num in buckets: buckets[num].append(i)
            else: buckets[num] = [i]
            
        for key in buckets.keys():
            if min_delta(buckets[key])<=k: return True
        return False


        

        