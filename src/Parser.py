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
    "IfStatement": lambda test, consequent, alternate : {
        "type": "IfStatement",
        "test": test,
        "consequent": consequent,
        "alternate": alternate
    },
    "ClassDeclaration": lambda identifier, superClass, constructor, methods : {
        **{
            "type": "ClassDeclaration",
            "name": identifier["name"],
            "constructor": constructor,
            "methods": methods
        },
        **({"superClass": superClass} if superClass is not None else {})
    },

    "Super": lambda : {
        "type": "Super"
    },
    "ThisExpression": lambda : {
        "type": "ThisExpression"
    },
    "ClassBody": lambda memberDefinition, classBody : {
        "type": "ClassBody",
        "body": classBody,
        "head": memberDefinition
    },
    "MemberDefinition": lambda value : {
        "type": "MemberDefinition",
        "value": value
    },
    "WhileStatement": lambda test, body : {
        "type": "WhileStatement",
        "test": test,
        "body": body
    },
    "DoWhileStatement": lambda body, test : {
        "type": "DoWhileStatement",
        "body": body,
        "test": test
    },
    "FunctionDeclaration": lambda name, params, body : {
        "type": "FunctionDeclaration",
        "name": name,
        "params": params,
        "body": body
    },
    "ParameterList": lambda params : {
        "type": "ParameterList",
        "params": params
    },
    "ReturnStatement": lambda argument : {
        "type": "ReturnStatement",
        "argument": argument
    },
    "BreakStatement": lambda : {
        "type": "BreakStatement"
    },
    "ContinueStatement": lambda : {
        "type": "ContinueStatement"
    },
    "ForStatement": lambda init, test, update, body : {
        "type": "ForStatement",
        "init": init,
        "test": test,
        "update": update,
        "body": body
    },
    "VariableStatement": lambda declarations : {
        "type": "VariableStatement",
        "declarations": declarations
    },
    "VariableDeclaration": lambda identifier, init : {
        "type": "VariableDeclaration",
        "id": identifier,
        "init": init
    },
    "NewExpression": lambda callee, arguments : {
        "type": "NewExpression",
        "callee": callee,
        "arguments": arguments
    },
    "SuperExpression": lambda callee, arguments : {
        "type": "SuperExpression",
        "callee": callee,
        "arguments": arguments
    },
    "VariableInitializer": lambda expression: {
        "type": "VariableInitializer",
        "init": expression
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
    "UnaryExpression": lambda operator, argument : {
        "type": "UnaryExpression",
        "operator": operator["value"],
        "argument": argument
    },
    "MemberExpression": lambda object, property, computed : {
        "type": "MemberExpression",
        "object": object,
        "property": property,
        "computed": computed
    },
    "CallExpression": lambda callee, arguments : {
        "type": "CallExpression",
        "callee": callee,
        "arguments": arguments
    },
    "NumericLiteral": lambda value : {
        "type": "NumericLiteral",
        "value": int(value)
    },
    "StringLiteral": lambda value : {
        "type": "StringLiteral",
        "value": value[1:-1]
    },
    "BooleanLiteral": lambda value : {
        "type": "BooleanLiteral",
        "value": value == 'true'
    },
    "LogicalAnd": lambda left, operator, right : {
        "type": "LogicalAnd",
        "left": left,
        "operator": operator["value"],
        "right": right
    },
    "LogicalOr": lambda left, operator, right : {
        "type": "LogicalOr",
        "left": left,
        "operator": operator["value"],
        "right": right
    },
    "NullLiteral": lambda value : {
        "type": "NullLiteral",
        "value": None
    },
    "UndefinedLiteral": lambda value : {
        "type": "UndefinedLiteral",
        "value": None
    },
    "Identifier": lambda value : {
        "type": "Identifier",
        "name": value
    },
    "ParenthesizedExpression": lambda expression: {
        "type": "ParenthesizedExpression",
        "expression": expression
    }
}

S_EXPRESSIONS_FACTORY = {
    "Program": lambda body: ['begin', body],
    "EmptyStatement": lambda value : None,
    "BlockStatement": lambda body: ['begin', body],
    "ExpressionStatement": lambda body: body,
    "BinaryExpression": lambda left, operator, right: [operator['value'], left, right],
    "FunctionDeclaration": lambda name, params, body : ["define", name, params, body],
    "ReturnStatement": lambda argument : ["return", argument],
    "BreakStatement": lambda : ["break"],
    "ContinueStatement": lambda : ["continue"],
    "Identifier": lambda value: value,
    "MemberExpression": lambda object, property, computed : ["member", object, property, computed],
    "CallExpression": lambda callee, arguments : ["call", callee, arguments],
    "AssignmentExpression": lambda left, operator, right: [operator['value'], left, right],
    "UnaryExpression": lambda operator, right: [operator['value'], right],
    "LogicalAnd": lambda left, operator, right : ["and", left, right],
    "LogicalOr": lambda left, operator, right : ["or", left, right],
    "NullLiteral": lambda value : None,
    "UndefinedLiteral": lambda value : None,
    "ParenthesizedExpression": lambda expression: expression,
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
            | EmptyStatement
            | VariableStatement
            | IfStatement
            | IterationStatement
            | FunctionDeclaration
            | ReturnStatement
            | BreakStatement
            | ContinueStatement
            | ClassDeclaration
            ;
        """
        if (self._lookahead["type"] == "{"):
            return self.BlockStatement()
        elif (self._lookahead["type"] == ";"):
            return self.EmptyStatement()
        elif (self._lookahead["type"] == "LET"):
            return self.VariableStatement()
        elif (self._lookahead["type"] == "IF"):
            return self.IfStatement()
        elif (self._lookahead["type"] == "WHILE"):
            return self.IterationStatement()
        elif (self._lookahead["type"] == "DO"):
            return self.IterationStatement()
        elif (self._lookahead["type"] == "FOR"):
            return self.IterationStatement()
        elif (self._lookahead["type"] == "DEF"):
            return self.FunctionDeclaration()
        elif (self._lookahead["type"] == "RETURN"):
            return self.ReturnStatement()
        elif (self._lookahead["type"] == "BREAK"):
            return self.BreakStatement()
        elif (self._lookahead["type"] == "CONTINUE"):
            return self.ContinueStatement()
        elif (self._lookahead["type"] == "CLASS"):
            return self.ClassDeclaration()
        else:
            return self.ExpressionStatement()

    def IterationStatement(self):
        """
        IterationStatement
            : WHILE '(' Expression ')' Statement
            | DO Statement WHILE '(' Expression ')'
            | FOR '(' Expression? ';' Expression? ';' Expression? ')' Statement
            ;
        """
        if (self._lookahead["type"] == "WHILE"):
            return self.WhileStatement()
        elif (self._lookahead["type"] == "DO"):
            return self.DoWhileStatement()
        elif (self._lookahead["type"] == "FOR"):
            return self.ForStatement()
        else:
            raise SyntaxError(f"Unexpected token: {self._lookahead}")

    def IfStatement(self):
        """
        IfStatement
            : IF '(' Expression ')' Statement
            | IF '(' Expression ')' Statement 'ELSE' Statement
            ;
        """
        self._eat("IF")
        self._eat("(")
        test = self.Expression()
        self._eat(")")
        consequent = self.Statement()
        alternate = None
        if (self._lookahead != None and self._lookahead["type"] == "ELSE"):
            self._eat("ELSE")
            alternate = self.Statement()
        return self._factory["IfStatement"](test, consequent, alternate)

    def FunctionDeclaration(self):
        """
        FunctionDeclaration
            : DEF Identifier '(' ParameterList? ')' ':' BlockStatement
            ;
        """
        self._eat("DEF")
        identifier = self.Identifier()
        self._eat("(")
        parameterList = self.ParameterList()
        self._eat(")")
        if self._lookahead != None and self._lookahead["type"] == ":":
            self._eat(":")
        
        if (self._lookahead != None and self._lookahead["type"] == "{"):
            body = self.BlockStatement()
        else:
            statement = self.Statement()
            body = self._factory["BlockStatement"]([statement])
            
        return self._factory["FunctionDeclaration"](identifier["name"], parameterList, body)

    def ParameterList(self):
        """
        ParameterList
            : Identifier
            | Identifier ',' ParameterList
            ;
        """
        parameterList = []
        if (self._lookahead != None and self._lookahead["type"] != ")"):
            parameterList = [self.Identifier()]
            while (self._lookahead != None and self._lookahead["type"] == ","):
                self._eat(",")
                parameterList.append(self.Identifier())
        return parameterList

    def ReturnStatement(self):
        """
        ReturnStatement
            : RETURN Expression? ';'
            ;
        """
        self._eat("RETURN")
        expression = None
        if (self._lookahead != None and self._lookahead["type"] != ";"):
            expression = self.Expression()
        self._eat(";")
        return self._factory["ReturnStatement"](expression)

    def BreakStatement(self):
        """
        BreakStatement
            : BREAK ';'
            ;
        """
        self._eat("BREAK")
        self._eat(";")
        return self._factory["BreakStatement"]()

    def ContinueStatement(self):
        """
        ContinueStatement
            : CONTINUE ';'
            ;
        """
        self._eat("CONTINUE")
        self._eat(";")
        return self._factory["ContinueStatement"]()

    def WhileStatement(self):
        """
        WhileStatement
            : WHILE '(' Expression ')' Statement
            ;
        """
        self._eat("WHILE")
        self._eat("(")
        test = self.Expression()
        self._eat(")")
        consequent = self.Statement()
        return self._factory["WhileStatement"](test, consequent)

    def DoWhileStatement(self):
        """
        DoWhileStatement
            : DO Statement WHILE '(' Expression ')'
            ;
        """
        self._eat("DO")
        consequent = self.Statement()
        self._eat("WHILE")
        self._eat("(")
        test = self.Expression()
        self._eat(")")

        if (self._lookahead != None and self._lookahead["type"] == ";"):
            self._eat(";")

        return self._factory["DoWhileStatement"](consequent, test)

    def ForStatement(self):
        """
        ForStatement
            : FOR '(' Expression? ';' Expression? ';' Expression? ')' Statement
            ;
        """
        self._eat("FOR")
        self._eat("(")
        
        init = None
        if (self._lookahead != None and self._lookahead["type"] != ";"):
            if (self._lookahead["type"] == "LET"):
                init = self.VariableStatementInit()
            else:
                init = self.Expression()
        
        self._eat(";")
        
        test = None
        if (self._lookahead != None and self._lookahead["type"] != ";"):
            test = self.Expression()
        
        self._eat(";")
        
        update = None
        if (self._lookahead != None and self._lookahead["type"] != ")"):
            update = self.Expression()
        
        self._eat(")")
        consequent = self.Statement()
        return self._factory["ForStatement"](init, test, update, consequent)

    def VariableStatement(self):
        """
        VariableStatement
            : LET DeclarationList ';'
            ;
        """
        init = self.VariableStatementInit()
        self._eat(";")
        return init

    def VariableStatementInit(self):
        self._eat("LET")
        declarationList = self.DeclarationList()
        return self._factory["VariableStatement"](declarationList)

    def DeclarationList(self):
        """
        DeclarationList
            : Declaration DeclarationList
            ;
        """
        declarationList = [self.Declaration()]

        while (self._lookahead != None and self._lookahead["type"] == ","):
            self._eat(",")
            declarationList.append(self.Declaration())

        return declarationList
    
    def ClassDeclaration(self):
        """
        ClassDeclaration
            : CLASS Identifier OptionalExtendsClause '{' ClassBody? '}'
            ;
        """
        self._eat("CLASS")
        identifier = self.Identifier()
        superClass = self.OptionalExtendsClause()
        
        self._eat("{")
        
        constructor = None
        methods = []
        
        while self._lookahead != None and self._lookahead["type"] != "}":
            method = self.ClassMethod()
            if method["name"] == "constructor":
                constructor = method
            else:
                methods.append(method)
                
        self._eat("}")
        
        return self._factory["ClassDeclaration"](identifier, superClass, constructor, methods)

    def ClassMethod(self):
        identifier = self.Identifier()
        self._eat("(")
        parameterList = self.ParameterList()
        self._eat(")")
        block = self.BlockStatement()
        body = block["body"]
        return self._factory["FunctionDeclaration"](identifier["name"], parameterList, body)

    def OptionalExtendsClause(self):
        """
        OptionalExtendsClause
            : EXTENDS Super
            | Empty
            ;
        """
        if (self._lookahead != None and self._lookahead["type"] == "EXTENDS"):
            self._eat("EXTENDS")
            return self.Identifier()
        return None

    def Super(self):
        """
        Super
            : SUPER
            ;
        """
        self._eat("SUPER")
        return self._factory["Super"]()

    def Declaration(self):
        """
        Declaration
            : Identifier
            | Identifier VariableInitializer
            ;
        """
        identifier = self.Identifier()

        init = None

        if (self._lookahead != None and self._lookahead["type"] == "SIMPLE_ASSIGN"):
            init = self.VariableInitializer()
            
        return self._factory["VariableDeclaration"](identifier, init)

    def VariableInitializer(self):
        """
        VariableInitializer
            : SIMPLE_ASSIGN AssignmentExpression
            ;
        """
        self._eat("SIMPLE_ASSIGN")
        return self.AssignmentExpression()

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
        if self._lookahead != None and self._lookahead["type"] == ";":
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
            : EqualityExpression
            | LeftHandSideExpression AssignmentOperator AssignmentExpression
            ;
        """
        left = self.LogicalExpression()

        if (self._isAssignmentOperator()):
            return self._factory["AssignmentExpression"](
                self._checkValidAssignmentTarget(left),
                self.AssignmentOperator(),
                self.AssignmentExpression()
            )
        return left

    
    def EqualityExpression(self):
        """
        EqualityExpression
            : RelationalExpression
            | RelationalExpression EQUALITY_OPERATOR EqualityExpression
            ;
        """
        return self._BinaryExpression("RelationalExpression", "EQUALITY_OPERATOR")
    
    def _isEqualityOperator(self):
        return (self._lookahead != None and 
            (self._lookahead["type"] == "EQUALITY_OPERATOR"))
    
    def EqualityOperator(self):
        return self._eat("EQUALITY_OPERATOR")
    
    def RelationalExpression(self):
        """
        RelationalExpression
            : AdditiveExpression
            | AdditiveExpression RelationalOperator RelationalExpression
            ;
        """
        return self._BinaryExpression("AdditiveExpression", "RELATIONAL_OPERATOR")

    def _checkValidAssignmentTarget(self, node):
        if (node["type"] == "Identifier" or node["type"] == "MemberExpression"):
            return node
        else:
            raise SyntaxError("Invalid assignment target")
    
    def _isAssignmentOperator(self):
        return (self._lookahead != None and 
            (self._lookahead["type"] == "SIMPLE_ASSIGN" or 
            self._lookahead["type"] == "COMPLEX_ASSIGN"))
    
    def _isRelationalOperator(self):
        return (self._lookahead != None and 
            (self._lookahead["type"] == "RELATIONAL_OPERATOR"))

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

    def LogicalExpression(self):
        """
        LogicalExpression
            : EqualityExpression
            | EqualityExpression (LOGICAL_AND | LOGICAL_OR) LogicalExpression
            ;
        """
        return self._BinaryExpression("EqualityExpression", 
            ["LOGICAL_AND", "LOGICAL_OR"])

    def LeftHandSideExpression(self):
        """
        LeftHandSideExpression
            : MemberExpression
            ;
        """
        return self.CallMemberExpression()
    
    def CallMemberExpression(self):
        """
        CallMemberExpression
            : MemberExpression
            | CallExpression
            | SuperExpression
            ;
        """
        if (self._lookahead != None and self._lookahead["type"] == "SUPER"):
            return self._CallExpression(self.Super())
        
        object = self.MemberExpression()
        
        while (self._lookahead != None and 
            (self._lookahead["type"] == "(" or 
            self._lookahead["type"] == "[" or 
            self._lookahead["type"] == ".")):
            if self._lookahead["type"] == "(":
                object = self._CallExpression(object)
            else:
                object = self._makeMemberExpression(object)
                
        return object
    
    def _CallExpression(self, callee):
        """
        CallExpression
            : CallExpression '(' ArgumentsOptional ')'
            | MemberExpression '(' ArgumentsOptional ')'
            ;
        """
        return self._factory["CallExpression"](
            callee,
            self._Arguments(),
        )

    def _Arguments(self):
        """
        Arguments
            : '(' ArgumentsList? ')'
            ;
        """
        self._eat("(")
        arguments = self._ArgumentsList()
        self._eat(")")
        return arguments
    
    def _ArgumentsList(self):
        """
        ArgumentsList
            : AssignmentExpression
            | AssignmentExpression ',' ArgumentsList
            ; 
        """
        arguments = []
        if (self._lookahead != None and self._lookahead["type"] != ")"):
            arguments.append(self.AssignmentExpression())
            while (self._lookahead != None and self._lookahead["type"] == ","):
                self._eat(",")
                arguments.append(self.AssignmentExpression())
        return arguments

    def MemberExpression(self):
        """
        MemberExpression
            : PrimaryExpression
            | PrimaryExpression '[' Expression ']'
            | PrimaryExpression '.' Identifier
            ;
        """
        object = self.PrimaryExpression()

        while (self._lookahead != None and 
            (self._lookahead["type"] == "[" or 
            self._lookahead["type"] == ".")):
            object = self._makeMemberExpression(object)

        return object
    
    def _makeMemberExpression(self, object):
        if (self._lookahead["type"] == "["):
            return self._makeComputedMemberExpression(object)
        else:
            return self._makePropertyMemberExpression(object)
    
    def _makeComputedMemberExpression(self, object):
        self._eat("[")
        expression = self.Expression()
        self._eat("]")
        return self._factory["MemberExpression"](object, expression, True)
    
    def _makePropertyMemberExpression(self, object):
        self._eat(".")
        identifier = self.Identifier()
        return self._factory["MemberExpression"](object, identifier, False)
    
    def PrimaryExpression(self):
        """
        PrimaryExpression
            : NumericLiteral
            | StringLiteral
            | BooleanLiteral
            | NullLiteral
            | UndefinedLiteral
            | Identifier
            | ParenthesizedExpression
            | ThisExpression
            | NewExpression
            ;
        """
        tokenType = self._lookahead["type"]
        value = self._lookahead["value"]

        if (tokenType == "NEW"):
            return self.NewExpression()

        if (tokenType == "THIS"):
            return self.ThisExpression()
        if (tokenType == "NUMBER"):
            self._eat("NUMBER")
            return self._factory["NumericLiteral"](value)
        
        if (tokenType == "STRING"):
            self._eat("STRING")
            return self._factory["StringLiteral"](value)
        
        if (tokenType == "BOOLEAN"):
            self._eat("BOOLEAN")
            return self._factory["BooleanLiteral"](value)
        
        if (tokenType == "NULL"):
            self._eat("NULL")
            return self._factory["NullLiteral"](value)
        
        if (tokenType == "UNDEFINED"):
            self._eat("UNDEFINED")
            return self._factory["UndefinedLiteral"](value)
        
        if (tokenType == "IDENTIFIER"):
            return self.Identifier()
        
        if (tokenType == "("):
            return self.ParenthesizedExpression()
        
        raise SyntaxError(f"Unexpected token: '{value}'")

    def NewExpression(self):
        """
        NewExpression
            : 'new' MemberExpression ArgumentsOptional
            ;
        """
        self._eat("NEW")
        memberExpression = self.MemberExpression()
        if (self._lookahead != None and self._lookahead["type"] == "("):
            arguments = self._Arguments()
            return self._factory["NewExpression"](memberExpression, arguments)
        else:
            return self._factory["NewExpression"](memberExpression, [])

    def SuperExpression(self):
        """
        SuperExpression
            : 'SUPER'
            | 'SUPER' '.' IDENTIFIER
            | 'SUPER' '(' ArgumentsOptional ')'
            ;
        """
        self._eat("SUPER")
        if (self._lookahead != None and self._lookahead["type"] == "."):
            self._eat(".")
            identifier = self.Identifier()
            return self._factory["SuperExpression"](identifier)
        elif (self._lookahead != None and self._lookahead["type"] == "("):
            arguments = self._Arguments()
            return self._factory["SuperExpression"](arguments)
        else:
            return self._factory["SuperExpression"]([])

    def ThisExpression(self):
        self._eat("THIS")
        return self._factory["ThisExpression"]()

    def ParenthesizedExpression(self):
        """
        ParenthesizedExpression
            : '(' Expression ')'
            ;
        """
        self._eat("(")
        expression = self.Expression()
        self._eat(")")
        return self._factory["ParenthesizedExpression"](expression)
    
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
            : UnaryExpression
            | MultiplicativeExpression MULTIPLICATIVE_OPERATOR UnaryExpression
            ;
        """
        return self._BinaryExpression("UnaryExpression", "MULTIPLICATIVE_OPERATOR")   

    def _BinaryExpression(self, builderName, operatorTokenTypes):
        builder = getattr(self, builderName)
        left = builder()

        # Normalize operatorTokenTypes to a list if it's a string
        if isinstance(operatorTokenTypes, str):
            operatorTokenTypes = [operatorTokenTypes]

        while (self._lookahead != None and self._lookahead["type"] in operatorTokenTypes):
            operator = self._eat(self._lookahead["type"])
            right = builder()
            left = self._factory["BinaryExpression"](left, operator, right)
        return left

    def UnaryExpression(self):
        """
        UnaryExpression
            : LeftHandSideExpression
            | ADDITIVE_OPERATOR UnaryExpression
            | UNARY_OPERATOR UnaryExpression
            ;
        """

        if (self._lookahead != None and 
            (self._lookahead["type"] == "ADDITIVE_OPERATOR" or 
             self._lookahead["type"] == "UNARY_OPERATOR" or 
             self._lookahead["type"] == "DECREMENT" or 
             self._lookahead["type"] == "INCREMENT"
             )):
            operator = self._eat(self._lookahead["type"])
            argument = self.UnaryExpression()
            return self._factory["UnaryExpression"](operator, argument)
        else:
            return self.UpdateExpression()

    def UpdateExpression(self):
        left = self.LeftHandSideExpression()

        if (self._lookahead != None and 
            (self._lookahead["type"] == "INCREMENT" or 
             self._lookahead["type"] == "DECREMENT")):
            operator = self._eat(self._lookahead["type"])
            return self._factory["UnaryExpression"](operator, left)
        
        return left

    def _eat(self, tokenType):
        token = self._lookahead
        if token["type"] != tokenType:
            raise SyntaxError(f'Expected {tokenType} but found {token["value"]}')

        self._lookahead = self._tokenizer.getNextToken()
        return token