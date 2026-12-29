class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # monotonic stack
        stack = []
        for a in asteroids:
            if a<0 and stack and stack[-1]>0: # colision
                if stack[-1]==abs(a):
                    stack.pop()
                elif stack[-1]>abs(a): continue
                else:
                    while stack and stack[-1]>0 and stack[-1]<abs(a):
                        stack.pop()
                    if not stack or stack[-1]<0: stack.append(a)
                    elif stack[-1]>abs(a): continue
                    else: stack.pop()
            else: # no colision
                stack.append(a)
            # right can never colide
        return stack


        

            
            


        