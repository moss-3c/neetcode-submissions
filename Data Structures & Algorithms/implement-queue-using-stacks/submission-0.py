class MyQueue:

    def __init__(self):
        self.s1 = [] # push. holds reserve plates (reverse order)
        self.s2 = [] # "correct" order of plates. pop from s2 until no more "correct" plates
        # when plate transffered from s1 to s2, order is naturally reversed

    def push(self, x: int) -> None:
        self.s1.append(x)

    def pop(self) -> int:
        
        self.refill()
        return self.s2.pop()

    def peek(self) -> int:
        self.refill()
        return self.s2[-1] if self.s2 else 0

    def refill(self) -> None: # transfer plates onto s2 if s2 ran out
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())

    def empty(self) -> bool:
        return not self.s1 and not self.s2


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()