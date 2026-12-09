class FreqStack:

    def __init__(self):
        self.stacks = []
        self.freqs = {} # key = number, val = frequency (index)
        # this way don't need to scan array when pushing
        # read freq from hashmap and push directly to that stack in arr

    def push(self, val: int) -> None:
        # how freq is val?
        i = self.freqs[val] = self.freqs.get(val, 0)

        if i >= len(self.stacks): # make new freq stack if needed
            self.stacks.append([])

        self.stacks[i].append(val) # add val to its stack
        self.freqs[val] += 1 # update freq


    def pop(self) -> int:
        # clean dangling stacks
        while not self.stacks[-1]: 
            self.stacks.pop() 
        # get result
        res = self.stacks[-1].pop()
        self.freqs[res] -= 1 # decrement frequency
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()