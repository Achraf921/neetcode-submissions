class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:

        # we can pretty much run DFS for all nodes, and return the one with the least depth
        # let's first build an adj list
        adj = {k:[] for k in range(n)}
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a) # since undirected
        

        # ok here, they key to optimize bruteforce is to do peeling, a leaf is never the 
        # best, we hence want to first run a pruning algorithm until left with 2
        # by removing all 1-edged nodes, removing all edges that involve them, and iterate
        # until left with only two roots to work on, let's first do the edge count
        # let's get a deep copy of our adj list to keep it for the later search

        adjcop = {k:[] for k in range(n)}
        for a,b in edges:
            adjcop[a].append(b)
            adjcop[b].append(a) # since undirected
        keys = set(adjcop.keys())

        while len(keys)>2:
            for node in list(keys): # first remove all the leaves
                if len(adjcop[node])<=1:
                    keys.remove(node)
            # then we remove all edges involving them 
            for node in adjcop.keys():
                new_list=[]
                for x in adjcop[node]:
                    if x in keys: new_list.append(x)
                adjcop[node] = new_list
            # and iterate if needed
        
        trials = list(keys)




        def tree_depth_dfs(n):
            q = deque()
            q.append([0,n])
            visited = set()
            max_depth = 0
            while q:
                d, cur = q.popleft()
                if cur in visited: continue
                visited.add(cur)
                for neigh in adj[cur]:
                    if neigh not in visited: # those aren't really necessary since tree
                        q.append([d+1, neigh])
                if not q: max_depth = d       
            return max_depth
        
        depths = [tree_depth_dfs(k) for k in trials]
        
        least = min(depths)
        res=[]
        for k in range(len(trials)):
            if depths[k]==least:
                res.append(trials[k])

        return res

        