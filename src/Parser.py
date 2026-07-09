from .Tokenizer import Tokenizer

class Parser:
    """
    Parses a string into an AST.
    """

    def __init__(self):
        self._string = ""
        self._tokenizer = Tokenizer()

    def parse(self, string):
        """
        Main entry point
        Program
            : Literal
            ;
        Literal
            : StringLiteral
            | NumericLiteral
            ;
        StringLiteral
            : STRING
            ;    
        NumericLiteral
            : NUMBER
            ;
        """
        self._string = string
        self._tokenizer.initialize(string)

        self._lookahead = self._tokenizer.getNextToken()

        return self.Program()

    def Program(self):
        return {
            "type": "Program",
            "body": [
                self.Literal()
            ]
        }

    def Literal(self):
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

    def _eat(self, tokenType):
        token = self._lookahead
        if token["type"] != tokenType:
            raise SyntaxError(f'Expected {token.type} but found {token.value}')

        self._lookahead = self._tokenizer.getNextToken()
        return token

    def NumericLiteral(self):
        token = self._eat('NUMBER')
        return {
            "type": 'NumericLiteral',
            "value": int(token["value"])
        }
    
    def StringLiteral(self):
        token = self._eat('STRING')
        return {
            "type": 'StringLiteral',
            "value": token["value"][1:-1]
        }