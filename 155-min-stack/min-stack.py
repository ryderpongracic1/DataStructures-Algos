class MinStack:

    def __init__(self):
        self.stack = []

        # strictly decreasing stack of minimums seen
        self.mins = [] # mins[-1] always holds current global min

    def push(self, value: int) -> None:
        self.stack.append(value)

        # val is the global min
        if not self.mins or value <= self.mins[-1]:
            self.mins.append(value)

    def pop(self) -> None:
        val = self.stack.pop()

        # val is the global min: pop mins to maintain the global min
        if val == self.mins[-1]:
            self.mins.pop()
            # mins[-1] now holds the previous min: current global min

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()