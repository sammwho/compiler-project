from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self):
        self.pos += 1

    def parse(self):
        statements = []
        while self.current():
            statements.append(self.statement())
        return statements

    def statement(self):
        var = self.current()
        self.eat()  # variable

        if self.current() != '=':
            raise Exception("Expected '='")
        self.eat()

        expr = self.expression()

        if self.current() == ';':
            self.eat()

        return AssignNode(var, expr)

    # Handles + and -
    def expression(self):
        left = self.term()

        while self.current() in ['+', '-']:
            op = self.current()
            self.eat()
            right = self.term()
            left = BinOpNode(left, op, right)

        return left

    # Handles * and /
    def term(self):
        left = self.factor()

        while self.current() in ['*', '/']:
            op = self.current()
            self.eat()
            right = self.factor()
            left = BinOpNode(left, op, right)

        return left

    # Handles numbers, variables, and parentheses
    def factor(self):
        token = self.current()

        if token == '(':
            self.eat()
            node = self.expression()

            if self.current() != ')':
                raise Exception("Missing closing parenthesis")
            self.eat()

            return node

        self.eat()

        if token.isdigit():
            return NumNode(token)

        if token.isidentifier():
            return VarNode(token)

        raise Exception(f"Invalid token: {token}")