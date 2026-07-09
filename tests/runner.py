from src.Parser import Parser

parser = Parser()

program = "123"
program = '"123"'
program = "'test'"

programs = [
    # '123',
    # '"123"',
    # "'test'",
    # "  'asdasda.' ",
    """
    // this is a single line comment
    12
    """,
    # "/* this is a multi line comment */",
    "123 // asdasd"
]

asts = []

for program in programs:
    # print(f"Parsing: {program}")
    try:
        ast = parser.parse(program)
        asts.append(ast)
    except SyntaxError as e:
        asts.append({"error": str(e)})


