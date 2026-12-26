class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        # ok so we pretty much want to take the optimal amount 
        # of bricks from the dictionary to build up to the string
        # causing the minimum amount of standalone characters
        # now this doesn't imply we only go by prefixes
        # and perhaps we may want to sort of slide the word in to see the
        # optimal layout, now we must think about the way we want to build
        # this trie, furthermore, I am not sige being greedy works here
        # for example if we go by the largest removable chunks
        # for neetcodes, with [eetcode, neet, code], well the largest being 
        # eetcode would leave us with 2 while neet+code leaves us with 1 
        # chracter remaining, making the case for some form of 
        # DP right where we run a knapsack on the working words right
        # the way we kinda do with word break

        # since we can re-use I am unsure if we actually need to count, but 
        # ends are kinda necessary
        class Trie():
            def __init__(self, ends):
                self.nexts = [None]*26
                self.ends = ends
        

        root = Trie(False) # doesn't represent any char, just the root
        for word in dictionary:
            cur = root
            for i in range(len(word)):
                if cur.nexts[ord(word[i])-ord('a')] is None:
                    nxt = Trie(False)
                    cur.nexts[ord(word[i])-ord('a')] = nxt
                else:
                    nxt = cur.nexts[ord(word[i])-ord('a')]
                if i==len(word)-1:
                    nxt.ends = True
                cur = nxt
        # after having buil the trie, we basically want to keep taking
        # from it in a take-skip fashion that with replacement, only 
        # condition being the word being taken away
        # not too sure how we'll memoize it now but since we 
        # are working with a string it doesn't seem very 
        # promising
        # sneetcodes, [sneet,code,neetcodes]
        memo = {}
        def rec_search(i): 
            if i>=len(s): return 0
            if i in memo: return memo[i]
            candidates = []
            build_up = ""
            cur = root
            word = s[i:]
            for c in word:
                if cur.nexts[ord(c)-ord('a')]!=None:
                    build_up+=c
                else: break
                cur = cur.nexts[ord(c)-ord('a')]
                if cur.ends:
                    candidates.append(build_up)
                
            # this should grab all candidates word, now we compute the
            # reccurence between all candidates and skipping, and hence
            # we may memo on the position
            best_count = float('+inf')
            for trial in candidates:
                tr = rec_search(i+len(trial)) #should never overflow
                if tr<best_count:  best_count=tr
            # now we try skip too
            skip = 1 + rec_search(i+1)
            if skip<best_count: best_count = skip
            memo[i]=best_count
            return best_count
        return rec_search(0)






                
                

