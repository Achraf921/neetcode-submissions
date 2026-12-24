class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        # this is a topological ordering question, we just hence need to try to walk the 
        # query and see if it ever lands to the rhs, let's first build the adjacnecy graph

        adj = {}

        for a, b in prerequisites:
            if a in adj:
                adj[a].append(b)
            else: 
                adj[a] = [b]
        

        answer = [False] * len(queries)
        for i, query in enumerate(queries): # we may want to do BFS from the start which may be exp
            start, end = query
            q = deque()
            q.append(start)
            visited = set()
            while q:
                cur = q.popleft()
                if cur==end: 
                    answer[i]=True
                    break
                if cur in visited: continue
                visited.add(cur)
                if cur not in adj: continue
                for neigh in adj[cur]:
                    if neigh not in visited:
                        q.append(neigh)
        
        return answer










        