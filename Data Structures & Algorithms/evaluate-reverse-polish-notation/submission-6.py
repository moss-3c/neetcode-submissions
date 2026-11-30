class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        operations = {
            "+": lambda n1, n2: n1 + n2,
            "-": lambda n1, n2: n1 - n2,
            "*": lambda n1, n2: n1 * n2,
            "/": lambda n1, n2: int(n1 / n2),
        }

        for token in tokens:
            if token in operations:
                n2, n1 = int(stack.pop()), int(stack.pop())
                res = operations[token](n1, n2)
                stack.append(res)
            else:
                stack.append(token)
        
        return int(stack.pop())