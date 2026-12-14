class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        prefixes = {} 
        pref = 0

        res = 0

        for n in nums:
            prefixes[pref] = prefixes.get(pref, 0) + 1
            pref += n
            
            # current prefix - encountered prefix == goal
            res += prefixes.get(pref - goal, 0)
        
        return res
            
            

        # 1 0 1 0 1
        # 0 1 1 2 2
        #       l r
        # k:V  k=pref,v=occurences
