import math
from collections import deque
class MinStack:

    def __init__(self):
        self.stack = deque()
        self.length = 0
        self.minimum = math.inf
        

    def push(self, val: int) -> None:
        if self.length == 0:
            self.stack.append((val,math.inf))
            self.minimum = val
            self.length = 1
        else:
            self.length += 1
            self.stack.append((val,self.minimum))
            if val < self.minimum:
                self.minimum = val
        

    def pop(self) -> None:
        val, min_val = self.stack.pop()
        if val == self.minimum:
            self.minimum = min_val
        

    def top(self) -> int:
        val,min_val = self.stack[-1]
        return val
        

    def getMin(self) -> int:
        return self.minimum
        
