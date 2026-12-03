class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # pair
        pair = list(zip(position, speed))
        # sort
        pair.sort(reverse=True)

        # now the cars are in order. starting from the end
        # (end=start now cuz reverse tho)
        stack = [(target - pair[0][0]) / pair[0][1]] # will hold time remaining for each fleet
        for d, v in pair[1:]:
            time = (target - d) / v
            # if stack has nothing
            # or if curr car doesn't catch up -> makes new fleet
            if time > stack[-1]:
                stack.append(time)
        
        return len(stack)

            

            
                


