class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        res = collections.deque()
        place = 10
        i = len(num) - 1
        carry = 0
        while i >= 0 or k > 0 or carry > 0: #37
            digit = k % place # next dig of k to add. if no nums left of k, digit=0
            digit2 = num[i] if i >= 0 else 0

            nextsum = digit + digit2 + carry # next sum to add to result
            res.appendleft(nextsum % 10) # nextsum = 17 -> add 7 to res
            carry = nextsum // 10 # nextsum = 17 -> carry=1
            
            k = k // 10
            i -= 1
        return list(res)


            


            
