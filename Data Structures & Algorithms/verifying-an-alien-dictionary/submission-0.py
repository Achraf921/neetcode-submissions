class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        # we could pretty much just compare all characters one to the next
        # and since it is a complete ordering, it is transitive

        ordering = {} # we'll create a mapping char-> order
        for i, c in enumerate(order):
            ordering[c]=i
        
        def is_ordered(a,b):
            for i in range(min(len(a),len(b))):
                if ordering[a[i]]>ordering[b[i]]: return False
                if ordering[a[i]]==ordering[b[i]]: continue
                if ordering[a[i]]<ordering[b[i]]: return True
            # if we got there it means that they are of same ordering on their shared
            if len(a)<=len(b): return True
            return False


        for i in range(len(words)-1):
            a, b = words[i], words[i+1]
            if is_ordered(a,b): continue
            else: return False
        return True


        