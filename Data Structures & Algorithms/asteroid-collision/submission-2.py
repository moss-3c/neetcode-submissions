class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # cheeks clapper
        stack = []

        for a in asteroids:
            # condition for collision
            # stack         a
            #   pos       neg
            #     -->   <--
            # (the stack has to exist btw)

            # while there is a collision ^
            while stack and stack[-1] > 0 and a < 0:
                diff = stack[-1] + a
                # 5 -3 -> 5 wins (diff > 0)
                if diff > 0:
                    a = None
                    break
                # 3 -5 -> -5 wins (diff < 0)
                elif diff < 0:
                    stack.pop()
                # eq -> both destoryed
                else:
                    a = None
                    stack.pop()
                    break
            
            if a: # if a was not destroyed
                stack.append(a)
        
        return stack
