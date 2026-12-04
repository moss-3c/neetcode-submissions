class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # stack
        # stack should be only increasing. 
        # bc once an element decreases u cant extend height forward anymore 
        # right bound of rec = when u hit a decreasing elem. left bound = stored as start index
        # (left bound = extend back = can extend back to the start idx of height you caused to be popped
        # if smaller height comes pop until stack.peek <= new elem
        # start index of new element = stack.peek's start
        # at the end, if stack still has heights, calc max heights for each of those
        # area = hiehgt * (r - l + 1)
        maxArea = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h: # if the height is smaller
                # pop until no longer true
                left, height = stack.pop() 
                # with each pop, compute the area the popped heigts would have formed
                # currindex is right bound. 
                # bc we are trying to extend each height on stack forward
                # and being removed by this loop means currindx is as far forward as it can extend
                maxArea = max(maxArea, height * (i - left)) # currindex = right + 1. curr can't be included in right

                # with each pop, extend back the left bound of curr height
                start = left
            stack.append((start, h))
            
        # in case stack has elements left
        for i, h in stack:
            # right bound = len(heights) - 1
            # left bound = i
            # width = r - l + 1
            # width = len(heights) - 1 - i + 1   # 1's cancel out
            maxArea = max(maxArea, h * (len(heights) - i))
        
        return maxArea