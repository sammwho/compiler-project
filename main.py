from lexer import Lexer
from parser import Parser
from tac_generator import TACGenerator
from optimizer import Optimizer

def run_compiler(code):
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    parser = Parser(tokens)
    ast = parser.parse()

    tac_gen = TACGenerator()
    tac = tac_gen.generate(ast)

    optimizer = Optimizer()
    optimized = optimizer.optimize(tac)

    return tac, optimized