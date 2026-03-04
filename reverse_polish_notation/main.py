from typing import List
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 0:
            return 0
        opp = {"+":lambda res,b:res + b ,
                "/":lambda res,b:int(res / b) , 
                "*":lambda res,b:res * b ,
                "-":lambda res,b:res - b 
        }
        stack = []
        for i in range(len(tokens)):
            
            if tokens[i] not in opp:
                stack.append(tokens[i])
            else: 
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(opp[tokens[i]](a,b))
        
        return int(stack[0])


tokens = ["2","1","+","3","*"]

cls = Solution()
print(cls.evalRPN(tokens))