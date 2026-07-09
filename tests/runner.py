from src.Parser import Parser

parser = Parser()

programs = [
    "42;",
    "'hello';",
    "123;",
    "\"asdasdas\";",
    "\n  // this is a comment  \n 123; \n"
]

asts = []

for program in programs:
    try:
        ast = parser.parse(program)
        asts.append(ast)
    except SyntaxError as e:
        asts.append({"error": str(e)})
