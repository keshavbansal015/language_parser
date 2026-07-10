from asyncio import base_events
from .Tokenizer import Tokenizer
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
    "BinaryExpression": lambda left, operator, right : {
        "type": "BinaryExpression",
        "left": left,
        "operator": operator["value"],
        "right": right
    },
    "AssignmentExpression": lambda left, operator, right : {
        "type": "AssignmentExpression",
        "operator": operator["value"],
        "left": left,
        "right": right
    },
    "UnaryExpression": lambda operator, right : {
        "type": "UnaryExpression",
        "operator": operator["value"],
        "right": right
    },
    "NumericLiteral": lambda value : {
        "type": "NumericLiteral",
        "value": int(value)
    },
    "StringLiteral": lambda value : {
        "type": "StringLiteral",
        "value": value[1:-1]
    },
    "Identifier": lambda value : {
        "type": "Identifier",
        "name": value
    }
}

S_EXPRESSIONS_FACTORY = {
    "Program": lambda body: ['begin', body],
    "EmptyStatement": lambda value : None,
    "BlockStatement": lambda body: ['begin', body],
    "ExpressionStatement": lambda body: body,
    "BinaryExpression": lambda left, operator, right: [operator['value'], left, right],
    "Identifier": lambda value: value,
    "AssignmentExpression": lambda left, operator, right: [operator['value'], left, right],
    "UnaryExpression": lambda operator, right: [operator['value'], right],
    "NumericLiteral": lambda value: int(value),
    "StringLiteral": lambda value: value[1:-1]
}

class Parser:
    """
    Parses a string into an AST.
    """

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
        elif (self._lookahead["type"] == "("):
            return self.ParenthesizedExpression()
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
            : AssignmentExpression
            ;
        """
        return self.AssignmentExpression()

    def AssignmentExpression(self):
        """
        AssignmentExpression
            : AdditiveExpression
            | LeftHandSideExpression AssignmentOperator AssignmentExpression
            ;
        """
        left = self.AdditiveExpression()

        if (self._isAssignmentOperator()):
            return self._factory["AssignmentExpression"](
                self._checkValidAssignmentTarget(left),
                self.AssignmentOperator(),
                self.AssignmentExpression()
            )
        return left

    def _checkValidAssignmentTarget(self, node):
        if (node["type"] == "Identifier"):
            return node
        else:
            raise SyntaxError("Invalid assignment target")
    
    def _isAssignmentOperator(self):
        return (self._lookahead != None and 
            (self._lookahead["type"] == "SIMPLE_ASSIGN" or 
            self._lookahead["type"] == "COMPLEX_ASSIGN"))

    def AssignmentOperator(self):
        """
        AssignmentOperator
            : SIMPLE_ASSIGN
            | COMPLEX_ASSIGN
            ;
        """
        if (self._lookahead["type"] == "SIMPLE_ASSIGN"):
            return self._eat("SIMPLE_ASSIGN")
        else:
            return self._eat("COMPLEX_ASSIGN")

    def LeftHandSideExpression(self):
        """
        LeftHandSideExpression
            : Identifier
            ;
        """
        return self.Identifier()
    
    def Identifier(self):
        token = self._eat("IDENTIFIER")
        return self._factory["Identifier"](token["value"])
    
    def AdditiveExpression(self):
        """
        AdditiveExpression
            : MultiplicativeExpression
            | AdditiveExpression ADDITIVE_OPERATOR MultiplicativeExpression
            ;
        """
        return self._BinaryExpression("MultiplicativeExpression", "ADDITIVE_OPERATOR")
    
    def MultiplicativeExpression(self):
        """
        MultiplicativeExpression
            : PrimaryExpression
            | MultiplicativeExpression MULTIPLICATIVE_OPERATOR PrimaryExpression
            ;
        """
        return self._BinaryExpression("PrimaryExpression", "MULTIPLICATIVE_OPERATOR")   

    def _BinaryExpression(self, builderName, operatorTokenType):
        builder = getattr(self, builderName)
        left = builder()

        while (self._lookahead != None and self._lookahead["type"] == operatorTokenType):
            operator = self._eat(operatorTokenType)
            right = builder()
            left = self._factory["BinaryExpression"](left, operator, right)
        return left

    def UnaryExpression(self):
        """
        UnaryExpression
            : ADDITIVE_OPERATOR UnaryExpression
            | PrimaryExpression
            ;
        """

        if (self._lookahead != None and self._lookahead["type"] == "ADDITIVE_OPERATOR"):
            operator = self._eat("ADDITIVE_OPERATOR")
            right_expression = self.UnaryExpression()
            return self._factory["UnaryExpression"](operator, right_expression)
        else:
            return self.PrimaryExpression()
    
    def PrimaryExpression(self):
        """
        PrimaryExpression
            : Literal
            | ParenthesizedExpression
            | LeftHandSideExpression
            ;
        """
        if (self._lookahead != None and self._isLiteral()):
            return self.Literal()
        elif (self._lookahead != None and self._lookahead["type"] == "("):
            return self.ParenthesizedExpression()
        
        return self.LeftHandSideExpression()
    
    def ParenthesizedExpression(self):
        """
        ParenthesizedExpression
            : '(' Expression ')'
            ;
        """

        self._eat("(")
        expression = self.Expression()
        self._eat(")")
        return expression

    def _isLiteral(self):
        return self._lookahead["type"] == "NUMBER" or self._lookahead["type"] == "STRING"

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