from src.Parser import Parser

parser = Parser()

program = "123"
program = '"123"'
program = "'test'"

programs = [
    '123',
    '"123"',
    "'test'",
    "  'asdasda.' "
]

asts = []

for program in programs:
    try:
        ast = parser.parse(program)
        asts.append(ast)
    except SyntaxError as e:
        asts.append({"error": str(e)})


