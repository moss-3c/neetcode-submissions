class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        res = 0

        # make prefix thing
        pre = [0]
        for n in nums:
            pre.append(pre[-1] + n)
        
        # stack
        stack = [] # pair: start, val
        for i, v in enumerate(nums):
            newStart = i # default start is itself
            # make sure it wins
            # 1 2 3 2 -> 3 gets kicked bc it biggr
            while stack and stack[-1][1] > v:
                start, val = stack.pop()
                newStart = start # wins over something = it can expand back
                # calc potential new product
                # prod = min (val) * sum
                res = max(res, val * (pre[i] - pre[start]))
            
            stack.append((newStart, v))
        
        while stack:
            start, val = stack.pop()
            res = max(res, val * (pre[-1] - pre[start])) # end is actual end
            # the fact a val can remain in stack until the end means its subarr can extend to nums end
        
        return res % 1000000007