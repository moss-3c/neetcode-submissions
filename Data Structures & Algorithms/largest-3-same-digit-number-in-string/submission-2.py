class Solution:
    def largestGoodInteger(self, num: str) -> str:
        maxgood = "0"

        # find substr of len3
        # update maxgood if substr is bigger

        if len(num) < 3:
            return ""

        for i in range(0, len(num) - 2):
            if num[i] == num[i+1] == num[i+2]:
                maxgood = max(num[i:i+3], maxgood)
        
        return "" if maxgood == "0" else maxgood
