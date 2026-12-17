class MinStack:

    def __init__(self):
        self.stack =[]
        self.minStack =[]
    def push(self, val: int) -> None:
        self.stack.append(val)
        # Find the minimum value so far
        val = min(val,self.minStack[-1] if self.minStack else val)
        # Store the current minimum
        self.minStack.append(val)
        
    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        #since it call the function to the calls the function not choosing directly to the stack, its time is 0(1) because it only has to call it 
        return self.minStack[-1]