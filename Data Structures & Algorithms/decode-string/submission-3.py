class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for c in s:
            if c != "]":
                stack.append(c)
            else:
                substr = ""
                while stack[-1] != "[":
                    substr += stack.pop() 
                substr = ''.join(reversed(substr)) # bc got this from stakc popping
                stack.pop()  # get rid of [

                num = ""
                while stack and stack[-1].isdigit():
                    num += stack.pop()
                num = int(num[::-1])

                stack.extend(substr * num)
        
        return ''.join(stack)

        # 2[a3[b]]c
        # 2[a3
        # substr: b
        # num = 3