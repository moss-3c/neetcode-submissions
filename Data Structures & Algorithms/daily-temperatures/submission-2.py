class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures) # default is 0

        # monotonically decreasing stack
        # stack stores the days that have yet to find a warmer temperature
        stack = [] # pair, (index, temp). index -> know where to store result

        for i, temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp: # while stack exists, or this temp is a warmer temp for .peek
                resindex, restemp = stack.pop()
                days = i - resindex
                res[resindex] = days
            stack.append((i, temp))
        
        return res
