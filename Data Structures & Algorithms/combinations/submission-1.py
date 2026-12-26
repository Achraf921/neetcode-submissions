class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # here we pretty much need to build a filtered power set 
        # on length k

        nums = list(range(1,n+1))
        curated_power_set = []

        for num in range(1,n+1):
            my_sets = [[num]]
            for s in curated_power_set:
                if len(s)>k-1: continue
                my_sets.append(s.copy() + [num])
            curated_power_set = curated_power_set + my_sets
        
        filtered_set = []
        for s in curated_power_set:
            if len(s)==k:
                filtered_set.append(s)
        return filtered_set

        