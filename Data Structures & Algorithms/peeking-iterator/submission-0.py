# Below is the interface for Iterator, which is already defined for you.
#
# class Iterator:
#     def __init__(self, nums: List[int]):
#         Initializes an iterator object to the beginning of a list.
#
#     def hasNext(self) -> bool:
#         Returns true if the iteration has more elements.
#
#     def next(self) -> int:
#         Returns the next element in the iteration.

class PeekingIterator:
    def __init__(self, iterator: Iterator):
        self.q = []
        self.pos = 0
        while iterator.hasNext():
            self.q.append(iterator.next())

    def peek(self) -> int:
        return self.q[self.pos] if self.hasNext() else 0

    def next(self) -> int:
        self.pos += 1
        return self.q[self.pos - 1]

    def hasNext(self) -> bool:
        return self.pos < len(self.q)


# Your PeekingIterator object will be instantiated and called as such:
# iter = PeekingIterator(Iterator(nums))
# while iter.hasNext():
#     val = iter.peek()   # Get the next element but not advance the iterator.
#     iter.next()         # Should return the same value as [val].
