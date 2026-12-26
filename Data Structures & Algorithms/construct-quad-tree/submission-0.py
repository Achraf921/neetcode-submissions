"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        # ik here one additional info is that n % 2 ==0
        # hence we don't need to bother about complex splits for non-even n
        n = len(grid)
        def rec_build(node,i,j,n): # assuming it always describes the bottom quadrant
            topl, topr, botl, botr = [i,j], [i,j+n//2], [i+n//2,j], [i+n//2,j+n//2]
            res_bool = []
            for seedx, seedy in [topl, topr, botl, botr]:
                starter = grid[seedx][seedy]
                res = True
                for k in range(n//2):
                    if not res: break # to break out of both
                    for v in range(n//2):
                        if grid[seedx+k][seedy+v] == starter: continue
                        else:
                            res=False
                            break
                res_bool.append((res,starter))
            # now we should know if any of our quadrant is entropy-free
            for i, tup in enumerate(res_bool):
                b, v = tup
                if i==0: #topl
                    if b:
                        node.topLeft = Node(val=v,isLeaf=True)
                    else:
                        tl = Node(val=67,isLeaf=False)
                        rec_build(tl, topl[0], topl[1], n//2)
                        node.topLeft = tl
                elif i==1: #topr
                    if b:
                        node.topRight = Node(val=v,isLeaf=True)
                    else:
                        tr = Node(val=67,isLeaf=False)
                        rec_build(tr, topr[0], topr[1], n//2)
                        node.topRight = tr
                elif i==2: #botl
                    if b:
                        node.bottomLeft = Node(val=v,isLeaf=True)
                    else:
                        bl = Node(val=67,isLeaf=False)
                        rec_build(bl, botl[0], botl[1], n//2)
                        node.bottomLeft = bl
                elif i==3: #botl
                    if b:
                        node.bottomRight = Node(val=v,isLeaf=True)
                    else:
                        br = Node(val=67,isLeaf=False)
                        rec_build(br, botr[0], botr[1], n//2)
                        node.bottomRight = br

        root = Node()
        strt = grid[0][0]
        no_entropy = True
        for i in range(n):
            if not no_entropy: break
            for j in range(n):
                if grid[i][j]==strt: continue
                else:
                    no_entropy = False
                    break
        if no_entropy:
            root.val = strt
            root.isLeaf= True
            return root
        else:
            rec_build(root,0,0,n)
            return root
            
                
                
                

        
