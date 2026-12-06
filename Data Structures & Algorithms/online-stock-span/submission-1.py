class StockSpanner:

    def __init__(self):
        self.stack = [] # pair: (price, span)
        # store groups of non-overlapping spans
        # eg. 1 2 3  1 2 -> ($3, 3span), ($2, 2span)
        # this works bc next only asks for currspan

    def next(self, price: int) -> int:
        span = 1 # include curr day

        while self.stack and price >= self.stack[-1][0]: # while currspan can consume prev spans
            span += self.stack[-1][1]
            self.stack.pop()

        self.stack.append((price, span))
        
        return span
        

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)