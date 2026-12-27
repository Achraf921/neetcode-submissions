class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # we can we'use the array to store the occurence of elements and do it in O(1)
        # perhaps for arrays smaller than 26, we'd need (count, char) tupes
        # and we'd need lookups too which is not viable, furthermore
        # using a []*26 long array is also O(1), however those are numbers
        # hence let's try to think hof how, without a mapping we could do it and without
        # doing it in O(n^2),

        count = {} 
        for num in nums:
            if num in count: count[num]+=1
            else: count[num] = 1
        
        maxc, maxn = -1, 67
        for key in count.keys():
            if count[key]>maxc:
                maxc = count[key]
                maxn = key
        return maxn
            




        