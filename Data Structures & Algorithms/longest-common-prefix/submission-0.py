class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # this is lowkey a trie problem, and we want to see where does the first end statement
        # is reached on the longest branch (through BFS I suppose)
        
        n = len(strs)
        class TrieNode():
            def __init__(self, count=0):
                self.next = [None]*26
                self.count = count
        root = TrieNode()

        # now we insert them all
        for word in strs:
            cur = root
            for c in word:
                if cur.next[ord(c)-ord('a')] is None:
                    cur.next[ord(c)-ord('a')] = TrieNode(count=1)
                else:
                    cur.next[ord(c)-ord('a')].count+=1
                cur = cur.next[ord(c)-ord('a')]
        
        # now we bfs on count=n and try to find the longest path, it should be unique
        
        longest_prefix = ""
        q = deque()
        q.append(root)
        visited = set()

        while q:
            cur = q.popleft()
            if cur in visited: continue
            visited.add(cur)
            for i, neigh in enumerate(cur.next):
                if neigh is not None and neigh.count==n and neigh not in visited:
                    longest_prefix += chr(i+ord('a'))
                    q.append(neigh)
        
        return longest_prefix


        

