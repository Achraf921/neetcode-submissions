class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        # here, moving optimally is maximizing your number of good stones
        # while minimizing the adversary's number, well no since we can have negative
        # stones

        # [1,1,1,9,9,9]

        # this kind of looks like a two player knapsack right, now here, playing optimally
        # is kinda hard to formalize, hence pushing me towards a two player knapsack
        # with alternating turns, now, the optimal target is the one that will yield a 
        # player the most point, running with both targets we should be able to knapsack
        # well it isn't a knapsack, it is just take 1, take 2, take 3

        memo = {} # state should be position in the array, well this is 2D too
        # since we must also take into account who is playing

        # we only want to add the alice_turn ones to alice
        # we will return [Alice_score, Bob_score]
        def dual_optimization(pos : int, alice_turn : bool):
            if pos>=len(stoneValue): return [0,0]
            if (pos, alice_turn) in memo: return memo[(pos, alice_turn)]
            best_split = [float('-inf'), float('-inf')]
            for k in [0,1,2]:
                if pos+k>=len(stoneValue): break
                cur = 0
                for i in range(pos, pos+k+1):
                    cur+= stoneValue[i]
                res = dual_optimization(pos+k+1, not alice_turn)
                # here is the optimization fork
                if alice_turn:
                    if res[0]+cur>best_split[0]: best_split = [res[0]+cur, res[1]]
                else:
                    if res[1]+cur>best_split[1]: best_split = [res[0], res[1]+cur]
            
            memo[(pos,alice_turn)]=best_split
            return best_split
    
        result = dual_optimization(0, True)
        if result[0]>result[1]: return 'Alice'
        elif result[1]>result[0]: return 'Bob'
        else: return 'Tie'





        