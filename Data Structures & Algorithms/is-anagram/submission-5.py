class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s,count_t = [0]*27, [0]*27

        #O(26*2) space
        #O(n) time
        # count sort
        if len(s) != len(t):
            return False

        for a, b in zip(s, t): # zip assumes same len so
            count_s[ord(a) - ord('a')] += 1
            count_t[ord(b) - ord('a')] += 1
        
        return count_s == count_t
            