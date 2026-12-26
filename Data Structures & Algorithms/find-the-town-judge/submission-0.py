class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # probably O(n):
        # let's first build the town adjancey list, find the potential mayors
        # and then iterate 

        adj = {k:set() for k in range(1, n+1)}

        for a,b in trust:
            adj[a].add(b)
        
        potential_mayors = []
        for pot in adj.keys():
            if len(adj[pot])==0: potential_mayors.append(pot)
        
        for mayor in potential_mayors:
            everyone_trusts = True
            for key in adj.keys():
                if mayor in adj[key] or key==mayor:continue
                else:
                    everyone_trusts = False
                    break
            if everyone_trusts: return mayor
        
        return -1
        