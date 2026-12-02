class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # (temp, index)
        res = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            # stack = temps that we haven't found higher temp for yet
            # higher temperature than highest on stack is found
            while stack and stack[-1][0] < temp:
                resindex = stack.pop()[1]
                res[resindex] = i - resindex 

            # temp is lower -> can put on stack
            stack.append((temp, i))
        
        return res