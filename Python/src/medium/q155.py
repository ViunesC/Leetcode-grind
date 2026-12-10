from collections import deque


class MinStack:
    """
    Leetcode 155: Min Stack
    """

    def __init__(self):
        self.min = None
        self.stack = deque() # store value, min_value

    def push(self, value: int) -> None:
        if self.min == None or value < self.min:
            self.min = value

        self.stack.append((value, self.min))

    def pop(self) -> None:
        self.stack.pop()

        if self.stack:
            self.min = self.stack[-1][1] # rollback
        else:
            self.min = None
        

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.min
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()