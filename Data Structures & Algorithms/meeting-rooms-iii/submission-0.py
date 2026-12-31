class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        # two min heaps, one of free room numbers an other of busy ones
        # ordered by finish/release time

        free_heap = [i for i in range(n)]
        busy_heap = []
        heapq.heapify(free_heap)

        meetings.sort(key = lambda x:x[0])
        res = [0]*n

        for s,e in meetings:
            while busy_heap and busy_heap[0][0]<=s:
                heapq.heappush(free_heap, heapq.heappop(busy_heap)[1]) # freeing
            
            if free_heap:
                room = heapq.heappop(free_heap)
                res[room]+=1
                heapq.heappush(busy_heap,[e,room])
            else: # this means there are no free rooms and we must wait
                # since the array is sorted, we are the priority one but it
                # will hence delay room release by whatever delay was triggered
                time, room = heapq.heappop(busy_heap)
                delay = time-s
                res[room]+=1
                heapq.heappush(busy_heap,[e+delay, room])
        
        # now we just pick the max

        max_idx, max_count = -1,-1
        for i,num in enumerate(res):
            if num>max_count:
                max_count=num
                max_idx=i
        return max_idx
            



        

        


        