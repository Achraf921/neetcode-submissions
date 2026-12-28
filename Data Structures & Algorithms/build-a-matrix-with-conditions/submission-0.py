class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        # ok so the relationships between numbers is either left, right
        # up or down, we could hence try to find a topological ordering
        # that satisfies all conditions, hoping we have in-degree 0 numbers 
        # to start with (which we should) and using them to sort of guide or 
        # build
        n,m = len(rowConditions),len(colConditions)
        # let's try to build the edge adj list
        # we'll sum the relationships into two
        # a -above->b and a-left->b hence starting in the top left corner I guess
        # for our in-degree zero 

        # ok here, we should actually do two topological orderings and two 
        # khans algorithm to figure out y and x respectively and then place
        adj_row = {i:[] for i in range(1,k+1)} # above -> below
        adj_col = {i:[] for i in range(1,k+1)}

        for above, below in rowConditions:
            adj_row[above].append(below)
        
        for left, right in colConditions:
            adj_col[left].append(right) # left-> right
        
        # now we need to think of how we want to build it, as I guess
        # moving really eagerly and taking as much space as possible could
        # leave us stuck, we may want to be greedy in the way we park numbers
        # having above relationships be as close as possible and left too
        # let's try to run khan's algorithm, but instead of discarding all
        # non-zero indegree from exiting the queue, we should build up their 
        # condition list from every pre-req exiting the queue

        indeg_row = {key:0 for key in adj_row.keys()}
        indeg_col = {key:0 for key in adj_row.keys()}

        for key in adj_row.keys():
            for neigh in adj_row[key]:
                indeg_row[neigh]+=1 # indegree compute
        for key in adj_col.keys():
            for neigh in adj_col[key]:
                indeg_col[neigh]+=1 # indegree compute
        
        start_col = []
        start_row = []
        for key in indeg_row.keys():
            i = indeg_row[key]
            if i==0: start_row.append(key)
        for key in indeg_col.keys():
            i = indeg_col[key]
            if i==0: start_col.append(key)
        
        sol = [[0]*k for _ in range(k)]
        col_cond = [-1]*(k+1)
        row_cond = [-1]*(k+1)

        # then we run khan's twice
        
        colq = deque(start_col)
        # we should not assume a topological ordering exists btw we'll use
        # the cond arrays to verfy it 
        colidx=0
        while colq:
            cur = colq.popleft()
            col_cond[cur] = colidx
            colidx+=1
            for neigh in adj_col[cur]:
                indeg_col[neigh]-=1
                if indeg_col[neigh]==0: colq.append(neigh)
        if colidx!=k: return []
        
        # we run the same for rows

        rowq = deque(start_row)
        rowidx = 0
        while rowq:
            cur = rowq.popleft()
            row_cond[cur] = rowidx
            rowidx+=1
            for neigh in adj_row[cur]:
                indeg_row[neigh]-=1
                if indeg_row[neigh]==0: rowq.append(neigh)
        if rowidx!=k: return []

        # ok now we just need to watch out for cycles by counting the number of
        # -1 contitions, we should have exactly two, being the first placed 
        # one and the null 0-index, as the other calibrate with max
        for n in range(1,k+1):
            y = row_cond[n]
            x = col_cond[n]
            sol[y][x]=n
        return sol
            



        
    