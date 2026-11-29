class MinStack:

    def __init__(self):
        self.stack = [] # the stack
        self.minstack = []
        self.minstack.append(float('infinity')) # minstack will b empty when first filled

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val <= self.minstack[-1]: # this will deal with dupes of min
            self.minstack.append(val)


    def pop(self) -> None:
        val = self.stack.pop()
        if val == self.minstack[-1]:
            self.minstack.pop()
        return val

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
