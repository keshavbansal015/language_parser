from src.Parser import Parser, S_EXPRESSIONS_FACTORY

parser = Parser(factory=S_EXPRESSIONS_FACTORY)
parser = Parser()
programs = [
    # "42; 12;",
    # "'hello';",
    # "123;",
    # "\"asdasdas\";",
    # "\n  // this is a comment  \n 123; \n",
    # "a = b = 2;",
    # "\n a = 1; \n b = 2;",
    # "42+1;",
    # "a+a;"
    "x+=1;"
]

asts = []

for program in programs:
    try:
        print(program)
        ast = parser.parse(program)
        asts.append(ast)
    except SyntaxError as e:
        asts.append({"error": str(e)})
