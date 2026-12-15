class Solution:
    def maximumRemovals(self, s: str, p: str, removable: List[int]) -> int:
        if not removable:
            return 0

        def isSubseq(p, s):
            j = 0
            for c in s:
                if p[j] == c:
                    j += 1
                    if j >= len(p):
                        return True
            return False
        
        l, r = 0, len(removable) # lower:remove none, high: remove all
        res = 0
        #arr.pop(idx)
        # l and r is the range of okay to remove, inclusive
        while l <= r: #??
            m = (l + r) // 2
            
            test = list(s) # conv to arr
            for index in removable[0:m]: # remove prefix
                test[index] = ''
            test = ''.join(test)

            valid = isSubseq(p, test)

            if valid:
                res = max(res, m) # record m as okay
                l = m + 1
            else:
                r = m - 1 # m doesn't work, r can't be m
        
        # res = the max index
        # but they want number of things
        return res



        

