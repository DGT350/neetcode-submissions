class Solution:
    def calPoints(self, operations: List[str]) -> int:
        #stack initializer 
        stack = []
        #for loop to traverse through the list 
        for op in operations:
            #if top = "+" then add the first two top element
            if op == "+" :
                stack.append(stack[-1] + stack[-2])
            elif op == "D":
                stack.append(2 * stack[-1])
            elif op == "C":
                stack.pop()
            else:
                stack.append(int(op))
        return sum(stack)