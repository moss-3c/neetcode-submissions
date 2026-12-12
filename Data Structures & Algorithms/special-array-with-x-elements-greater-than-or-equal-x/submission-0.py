class Solution:
    def specialArray(self, nums: List[int]) -> int:
        # upper bound : len(nums)
        # lower bound: 1

        def isAnswer(m):
            k = 0
            for n in nums:
                if n >= m: k += 1
            return k

        # binary search the answer space
        l, r = 1, len(nums)
        while l <= r:
            m = (l + r) // 2

            k = isAnswer(m) # k=number of nums >= m

            # if not enough nums are >= m
            # m should be smaller
            if k < m:
                r = m - 1
            elif k > m:
                l = m + 1
            else:
                return m
                



        return -1
