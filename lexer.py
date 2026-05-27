import re

class Lexer:
    def __init__(self, code):
        self.code = code

    def tokenize(self):
        # Supports variables, numbers, operators, parentheses
        pattern = r'\d+|[a-zA-Z_]\w*|[()+\-*/=;]'
        tokens = re.findall(pattern, self.code)
        return tokens