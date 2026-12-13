class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        

        for i in range(len(haystack) - len(needle) + 1):
                j = 0
                while j < len(needle):
                    if needle[j] != haystack[i + j]: # mismatch
                        # skip loop
                        break
                    j += 1
                if j == len(needle): # if matched to end with no issue
                    return i
        
        return -1