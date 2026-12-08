class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for c in s:
            if c != "]":
                stack.append(c) 
            else:  # end of substr found
                substr = "" # 2[a3[b
                while stack[-1] != "[": # build substr
                    substr = stack.pop() + substr
                # 2[a3[
                stack.pop()
                # 2[a3
                multiplier = ""
                while stack and stack[-1].isdigit():
                    multiplier = stack.pop() + multiplier
                
                # 2[a
                stack.append(int(multiplier) * substr)

                # 2[abbb
        
        return "".join(stack)