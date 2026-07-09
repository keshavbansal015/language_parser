from .Tokenizer import Tokenizer


class Parser:
    """
    Parses a string into an AST.
    """
    # Default AST node factories
    DEFAULT_FACTORY = {
        "Program": lambda value : {
            "type": "Program",
            "body": value
        },
        "BlockStatement": lambda value : {
            "type": "BlockStatement",
            "body": value
        },
        "EmptyStatement": lambda : {
            "type": "EmptyStatement"
        },
        "ExpressionStatement": lambda value : {
            "type": "ExpressionStatement",
            "expression": value
        },
        "NumericLiteral": lambda value : {
            "type": "NumericLiteral",
            "value": int(value)
        },
        "StringLiteral": lambda value : {
            "type": "StringLiteral",
            "value": value[1:-1]
        }
    }

    S_EXPRESSIONS_FACTORY = {
        "Program": lambda body: ['begin', body],
        "EmptyStatement": lambda value : None,
        "BlockStatement": lambda body: ['begin', body],
        "ExpressionStatement": lambda body: body,
        "NumericLiteral": lambda value: int(value),
        "StringLiteral": lambda value: value[1:-1]
    }

    def __init__(self, factory = DEFAULT_FACTORY):
        self._string = ""
        self._tokenizer = Tokenizer()
        self._factory = factory

    def parse(self, string):
        """
        Main entry point
        """
        self._string = string
        self._tokenizer.initialize(string)

        self._lookahead = self._tokenizer.getNextToken()

        return self.Program()

    def Program(self):
        """
         Program
            : StatementList
            ;
        """
        return self._factory["Program"](self.StatementList())

    def StatementList(self, stopLookahead = None):
        """
        StatementList
            : Statement StatementList
            ;
        """
        statementList = [self.Statement()]

        while (self._lookahead != None and self._lookahead["type"] != stopLookahead):
            statementList.append(self.Statement())

        return statementList
    
    def Statement(self):
        """
        Statement
            : ExpressionStatement
            | BlockStatement
            ;
        """
        if (self._lookahead["type"] == "{"):
            return self.BlockStatement()
        elif (self._lookahead["type"] == ";"):
            return self.EmptyStatement()
        else:
            return self.ExpressionStatement()

    def EmptyStatement(self):
        """
        EmptyStatement
            : ';'
            ;
        """
        self._eat(";")
        return self._factory["EmptyStatement"]()
    
    def BlockStatement(self):
        """
        BlockStatement
            : '{' Optional StatementList '}'
            ;
        """
        self._eat("{")

        statementList = []
        if (self._lookahead["type"] != "}"):
            statementList = self.StatementList("}")
        
        self._eat("}")
        
        return self._factory["BlockStatement"](statementList)

    def ExpressionStatement(self):
        """
        ExpressionStatement
            : Expression ';'
            ;
        """

        expression = self.Expression()
        self._eat(';')
        return self._factory["ExpressionStatement"](expression)

    def Expression(self):
        """
        Expression
            : Literal
            ;
        """

        return self.Literal()

    def Literal(self):
        """
        Literal
            : StringLiteral
            | NumericLiteral
            ;
        """

        try:
            if self._lookahead["type"] == "NUMBER":
                return self.NumericLiteral()
            if self._lookahead["type"] == "STRING":
                return self.StringLiteral()
            
        except TypeError as e:
            print("Error: ", e)
        except:
            print("Error: ", self._lookahead)
            raise SyntaxError(f'Expected Literal but found {self._lookahead.value}')

    def NumericLiteral(self):
        """
        NumericLiteral
            : NUMBER
            ;
        """
        token = self._eat('NUMBER')
        return self._factory["NumericLiteral"](token["value"])
    
    def StringLiteral(self):
        """
        StringLiteral
            : STRING
            ;    
        """
        token = self._eat('STRING')
        return self._factory["StringLiteral"](token["value"])
    
    def _eat(self, tokenType):
        token = self._lookahead
        if token["type"] != tokenType:
            raise SyntaxError(f'Expected {tokenType} but found {token["value"]}')

        self._lookahead = self._tokenizer.getNextToken()
        return token