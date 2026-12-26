class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = {}
        
        for tup,v in zip(equations, values):
            a,b = tup
            if a in adj:
                adj[a].append((v,b))
            else:
                adj[a] = [(v,b)]
            
            if b in adj:
                adj[b].append((1/v,a))
            else:
                adj[b] = [(1/v,a)]
        
        # then using that, we should try to run BFS on all the queries, multiplying
        # along the edges, and see if it ever takes us to our desired result

        def bfs_search(start, target):
            q = deque()
            q.append((1,start))
            visited = set()
            while q:
                res, node = q.popleft()
                if node in visited: continue
                visited.add(node)
                if node not in adj: return -1.
                for val, neigh in adj[node]:
                    if neigh == target: return res*val
                    elif neigh not in visited:
                        q.append((res*val, neigh))
            
            return -1.


        res = []
        for a,b in queries:
            res.append(bfs_search(a,b))
        return res











                