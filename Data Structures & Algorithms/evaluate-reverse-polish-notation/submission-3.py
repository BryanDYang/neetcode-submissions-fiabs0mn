class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num_stack = []

        for t in tokens:
            if t in {"+", "-", "*", "/"}:
                b = num_stack.pop()
                a = num_stack.pop()
                if t == "+":
                    num_stack.append(a + b)
                elif t == "-":
                    num_stack.append(a - b)
                elif t == "*":
                    num_stack.append(a * b)
                else:
                    num_stack.append(int(a / b))
            else:
                num_stack.append(int(t))
        
        return num_stack.pop()