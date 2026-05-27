class TACGenerator:
    def __init__(self):
        self.temp_count = 0
        self.code = []

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def generate_expr(self, node):
        if hasattr(node, 'value'):
            return node.value
        if hasattr(node, 'name'):
            return node.name

        left = self.generate_expr(node.left)
        right = self.generate_expr(node.right)

        temp = self.new_temp()
        self.code.append(f"{temp} = {left} {node.op} {right}")
        return temp

    def generate(self, ast):
        self.code = []
        for stmt in ast:
            result = self.generate_expr(stmt.expr)
            self.code.append(f"{stmt.var} = {result}")
        return self.code