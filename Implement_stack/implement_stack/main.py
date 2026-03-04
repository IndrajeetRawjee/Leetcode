class MyQueue:
    
    def __init__(self):
        self.mainStack = []
        self.sideStack = []

    def push(self, x: int) -> None:
        self.mainStack.append(x)

    def pop(self) -> int:
        if self.empty():
            raise IndexError("pop from empty queue")
        while True:
            res = self.mainStack.pop()
            if self.empty():
                while len(self.sideStack)>0:
                    item = self.sideStack.pop()
                    self.mainStack.append(item) 
                return res
            else:
                self.sideStack.append(res)

    def peek(self) -> int:
        if self.empty():
            raise IndexError("peek from empty queue")
            
        return self.mainStack[0]


    def empty(self) -> bool:
        if len(self.mainStack) != 0:
            return False
        else: return True


# Your MyQueue object will be instantiated and called as such:
obj = MyQueue()
obj.push(4)
obj.push(3)
param_2 = obj.pop()
param_3 = obj.peek()
param_4 = obj.empty()
print(param_2)
print(param_3)
print(param_4)
