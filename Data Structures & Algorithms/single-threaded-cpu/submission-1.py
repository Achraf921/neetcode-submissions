class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # so it seems like we want a min heap of all of the available tasks at 
        # time t, sorted both on processing time and then index
        # we first I suppose need to sort the tasks on enqueue time, have 
        # a timer variable, and then build the index order from that 
        indexed_tasks = [[enq, proc, i] for i, (enq, proc) in enumerate(tasks)]
        # we then want to sort them on enq time now that index is safe
        indexed_tasks.sort(key=lambda x: x[0]) # O(nlogn)
        indexed_tasks = deque(indexed_tasks)
        # enq, proc, i
        time = indexed_tasks[0][0] # start time is the earliest task
        sol = []
        heap = []
        # initial fill
        while indexed_tasks and indexed_tasks[0][0]<=time: # we push all available tasks
                #.                   [processing time, index]
                heapq.heappush(heap, [indexed_tasks[0][1], indexed_tasks[0][2]])
                indexed_tasks.popleft()

        while heap:
            # we complete 1 task
            completed = heapq.heappop(heap)
            sol.append(completed[1]) # we add it's index
            time+=completed[0] # we update it's processing time
            if indexed_tasks and time<indexed_tasks[0][0]: time = indexed_tasks[0][0]
            while indexed_tasks and indexed_tasks[0][0]<=time: # we push all available tasks
                #.                  [processing time, index]
                heapq.heappush(heap ,[indexed_tasks[0][1], indexed_tasks[0][2]])
                indexed_tasks.popleft() # removing

        return sol


        