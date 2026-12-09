class FreqStack:

    def __init__(self):
        self.freqs = []

    def push(self, val: int) -> None:
        for stack in self.freqs:
            if val not in stack:
                stack.append(val)
                return
        # if new freq is needed
        self.freqs.append([val])

    def pop(self) -> int:
        while not self.freqs[-1]: # if last 'freq' is empty
            self.freqs.pop() # get rid of it
        return self.freqs[-1].pop() # now get teh val


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()