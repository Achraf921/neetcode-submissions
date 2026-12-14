class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        # DSU
        dsu = {}
        size = {}
        for num in range(len(nums)):
            dsu[num]=num
            size[num] = 1
        
        def pc_search(u):
            if dsu[u]==u: return u
            rep = pc_search(dsu[u])
            dsu[u]=rep
            return rep
        def merge(a,b):
            rep1 = pc_search(a)
            rep2 = pc_search(b)
            if rep1==rep2: return
            if size[rep1]>=size[rep2]:
                dsu[rep2]=rep1
                size[rep1]+=size[rep2]
                del size[rep2]
            else:
                dsu[rep1]=rep2
                size[rep2]+=size[rep1]
                del size[rep1]
        for a in range(len(nums)):
            for b in range(len(nums)):
                if math.gcd(nums[a],nums[b])>1:
                    merge(a,b)
        
        # we want to know if we have a joint component
        return len(size.keys())==1




