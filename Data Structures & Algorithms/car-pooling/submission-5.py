class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        # I would say this is kind of an interval's problem, and we pretty much want to compute the 
        # max load alond each intervals, and see if it will ever overflow capacity

        # we have no assumtion on the trips being sorted, 
        # this is kind of an interval's problem where we want to add up overlapping 
        # intervals, and see if it ever reaches max

        trips.sort(key=lambda x:x[1])
        # looking ahead for overlaps would cost us O(n^2)
        # finding all overlapping stops is O(n^2) worst case meaning we must do it another way
        # perhaps a sliding window or two pointers where we move the pointer up till it doesn't
        # overlap, and then move the left pointer and keep moving until done, may work 
        # in O(n)
        l,r=0,0
        tot = 0
        tot_heap=[]
        while r<len(trips):
            if not tot_heap or tot_heap[0][0]>trips[r][1]: # i.e they stricly overlap
                tot+=trips[r][0]
                heapq.heappush(tot_heap,[trips[r][2], trips[r][0], r])  # max heap
                                        # end, capacity, index
                if tot>capacity: return False
                r+=1
            else: # we move the left pointer
                while tot_heap and tot_heap[0][2]<r and tot_heap[0][0]<=trips[r][1]: # while they don't overlap
                    tot-=heapq.heappop(tot_heap)[1]
        return True


            

