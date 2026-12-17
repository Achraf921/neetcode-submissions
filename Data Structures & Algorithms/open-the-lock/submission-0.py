class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        # this is highkey a graph path existance problem with dead paths
        # and pretty much BFS w/ a set of states to avoid
        # let's try to build the state using an adj list 
        
        adj = {}
        for a in range(10):
            for b in range(10):
                for c in range(10):
                    for d in range(10):
                        # we pretty much want to build an adj list from current state to nxt
                        cur = chr(ord('0')+a)+chr(ord('0')+b)+chr(ord('0')+c)+chr(ord('0')+d)
                        adj[cur] = []
                        for ak in [1,0,-1]:
                            adj[cur].append(chr(ord('0')+(a+ak)%10)+cur[1:])
                        for bk in [1,0,-1]:
                            adj[cur].append(cur[0]+chr(ord('0')+(b+bk)%10)+cur[2:])
                        for ck in [1,0,-1]:
                            adj[cur].append(cur[:2]+chr(ord('0')+(c+ck)%10)+cur[3])
                        for dk in [1,0,-1]:
                            adj[cur].append(cur[:3]+chr(ord('0')+(d+dk)%10)) # all steps reachable from one step
                            # away

        # then we just do a careful BFS, passing the count into the q as well

        q = deque()
        q.append([0,'0000'])
        visited = set()
        dead = set(deadends)
        if '0000' in dead: return -1
        if '0000' == target: return 0
        while q:
            count, cur = q.popleft()
            if cur in visited: continue
            visited.add(cur)
            # deadends should never get pushed so no need to add an extra check
            for neigh in adj[cur]:
                if neigh not in visited and neigh not in dead:
                    if neigh==target: return count+1
                    q.append([count+1, neigh])
        return -1

                                    