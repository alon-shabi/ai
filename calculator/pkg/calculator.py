import operator

PRECEDENCE = {
    "*": 2,
    "/": 2,
    "+": 3,
    "-": 1
}

class Calculator:
    def __init__(self):
        self.ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
        }

    def evaluate(self, expression):
        # simplified evaluation logic (existing code remains)
        return eval(expression)
