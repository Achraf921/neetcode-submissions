class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # isn't that a 3D knapsack, we are constrainted on both capital and 
        # time, we must hence find the sequence of k projects that 
        # maximizes captial, bruteforce would be to try every sequence
        # k-long possible, this is like a 3D knapsack

        # actually, all projects are profitable and cap grows everytime, we hence
        # just need to get the biggest profit project available at capital x
        # and update the heap at x+1, now, doing so naively by just searching the 
        # whole heap is pretty much O(n), one thing we can do though, it progress
        # ively push capital fitting projects with two heaps, one that's not 
        # fitting yet, and one that fits the capital, but we still may have 
        # to search the 2nd heap for a bit, perhaps the 2nd heap should be indexed 
        # on capital, and be a min heap, while the other is a max heap on profit
        # let me make the tuples

        capitalization = w
        picks = k 

        # let's first build the capitalisation fitting heap, max heap on their pro
        #-fits
        money_heap = [] # max on profits
        projects_heap = [] # min on capital
        for i in range(len(profits)):
            if capital[i]<=capitalization:
                heapq.heappush(money_heap, -profits[i])
            else: 
                heapq.heappush(projects_heap, [capital[i], profits[i]])
        

        while picks!=0 and money_heap:
            capitalization+=-heapq.heappop(money_heap) # increment
            picks-=1
            # fill
            while projects_heap and projects_heap[0][0]<=capitalization:
                new_p = heapq.heappop(projects_heap)[1]
                heapq.heappush(money_heap, -new_p)
        
        return capitalization



