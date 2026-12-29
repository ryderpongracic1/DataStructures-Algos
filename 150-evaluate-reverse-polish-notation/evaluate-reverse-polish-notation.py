class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        operations = {'+', '-', '/', '*'}

        # operator comes AFTER its operands
        # on operator: get 2 most recently available operands
        stack = []

        for token in tokens:
            if token not in operations:
                stack.append(int(token))
                continue

            # token is an operator: get 2 operands
            num2 = stack.pop()
            num1 = stack.pop()

            if token == '+':
                num = num1 + num2
            elif token == '-':
                num = num1 - num2
            elif token == '*':
                num = num1 * num2
            else:
                num = int(num1 / num2)

            # result becomes an operand
            stack.append(num)

        return stack[0]