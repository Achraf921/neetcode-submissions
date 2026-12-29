class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        # a critical edge is an edge that is common to every MST
        # a pseudo critical edge is one that appears in at least one
        # MST
        # hence here, we trivially run kruskals w/ DSU and look for ties 
        # in the heap, as an indicator of critial/pseudo critical
        # using the safe edge theorem

        # critical : running kruskal's without it would increment
        # the MST weight
        # pseudo-critical: weight wouldn't increment 

        # run kruskals and do all non-ties as critical
        # then for each edge, build a MST from it and see if it's
        # weight is the same as the true MST
        # hence we need to write two modified kruskals


        sol = [[],[]]
        heap = []
        adj ={i:[] for i in range(n)}
        for a, b, w in edges:
            adj[a].append([w,b])
            adj[b].append([w,a])
        cut = set()
        # let's start with 0
        heapq.heappush(heap, [0,0,0]) # w, a, b
        min_weight = 0
        edge_count = -1 # since we don't want to count that first pop
        while heap and edge_count<n-1:
            dist, d, pred = heapq.heappop(heap)
            if d in cut: continue
            cut.add(d)
            edge_count+=1
            min_weight+=dist
            for wt, neigh in adj[d]:
                heapq.heappush(heap, [wt,neigh,d])
        # now that we have the minimum weight, we run a for loop on
        # all edges and see which one don't allow construction at a min
        # weight

        for a,b,w in edges:
            heap = []
            heapq.heappush(heap, [0,0,0]) # w, a, b
            weight = 0
            cut = set()
            edge_count = -1 # since we don't want to count that first pop
            while heap and edge_count<n-1:
                dist, d, pred = heapq.heappop(heap)
                if d in cut: continue
                if (pred,d,dist) == (a,b,w) or (d,pred,dist) == (a,b,w): 
                    continue # without it
                cut.add(d)
                edge_count+=1
                weight+=dist
                for wt, neigh in adj[d]:
                    heapq.heappush(heap, [wt,neigh,d])

            if weight!=min_weight:
                sol[0].append([a,b,w])

        crit = set((a,b,w) for a,b,w in sol[0])
        # now we find pseudo criticals:
        for a,b,w in edges:
            if (a,b,w) in crit: continue
            # otherwise we want to run kruskals with that edge already
            # taken
            cut = set([a,b])
            weight = w
            heap = []
            edge_count=1
            for wt, neigh in adj[a]:
                heapq.heappush(heap, [wt, neigh, a])
            for wt, neigh in adj[b]:
                heapq.heappush(heap, [wt, neigh, b])

            while heap and edge_count<n-1:
                dist, d, pred = heapq.heappop(heap)
                if d in cut: continue
                cut.add(d)
                edge_count+=1
                weight+=dist
                for wt, neigh in adj[d]:
                    heapq.heappush(heap, [wt,neigh,d])
            if weight==min_weight:
                    # this implies there exist a MST that contais this edge
                sol[1].append([a,b,w])
        edgemap = {}
        for i,tup in enumerate(edges):
            a,b,w = tup
            edgemap[(a,b,w)] = i
        sol1 = []
        sol2 = []
        for a,b,w in sol[0]:
            sol1.append(edgemap[(a,b,w)])
        for a,b,w in sol[1]:
            sol2.append(edgemap[(a,b,w)])
        return [sol1,sol2]
            


        




        