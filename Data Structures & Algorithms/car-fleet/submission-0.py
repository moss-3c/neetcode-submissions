class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # pair
        pair = list(zip(position, speed))
        # sort
        pair.sort(reverse=True)

        # now the cars are in order. starting from the end
        # (end=start now cuz reverse tho)
        stack = [] # will hold time remaining for each fleet
        for p in pair:
            time = (target - p[0]) / p[1]
            # if stack has nothing
            # or if curr car doesn't catch up -> makes new fleet
            if not stack or time > stack[-1]:
                stack.append(time)
        
        return len(stack)

            

            
                


