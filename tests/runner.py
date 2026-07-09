from src.Parser import Parser

parser = Parser()

program = "12\"42\""

ast = parser.parse(program)