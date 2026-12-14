class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        res = 0
        l = len(pref)

        for w in words:
            if len(w) < l:
                continue
            if pref == w[0:l]:
                res += 1
        
        return res
