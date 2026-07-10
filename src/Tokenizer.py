import re

class Tokenizer:

    def __init__(self):
        self.spec = [
            # COMMENTS
            (r'^//.*', None),
            (r'^/\*[\s\S]*\*/', None),
            
            # WHITESPACES
            (r'^\s', None),
            (r'^\n', None),

            # OPERATORS
            (r'^&&', 'LOGICAL_AND'),
            (r'^\|\|', 'LOGICAL_OR'),
            (r'^!=', 'EQUALITY_OPERATOR'),
            (r'^==', 'EQUALITY_OPERATOR'),
            (r'^<=', 'RELATIONAL_OPERATOR'),
            (r'^>=', 'RELATIONAL_OPERATOR'),
            (r'^\+=', 'COMPLEX_ASSIGN'),
            (r'^\-=', 'COMPLEX_ASSIGN'),
            (r'^\*=', 'COMPLEX_ASSIGN'),
            (r'^\/=', 'COMPLEX_ASSIGN'),

            (r'^!', 'UNARY_OPERATOR'),
            (r'^\-\-', 'DECREMENT'),
            (r'^\+\+', 'INCREMENT'),
            (r'^[*/]', 'MULTIPLICATIVE_OPERATOR'),
            (r'^[+-]', 'ADDITIVE_OPERATOR'),
            (r'^<', 'RELATIONAL_OPERATOR'),
            (r'^>', 'RELATIONAL_OPERATOR'),
            (r'^=', 'SIMPLE_ASSIGN'),

            # PUNCTUATORS
            (r'^\(', '('),
            (r'^\)', ')'),
            (r'^;', ';'),
            (r'^\{', '{'),
            (r'^\}', '}'),
            (r'^,', ','),
            (r'^:', ':'),
            (r'^\.', '.'),
            (r'^\[', '['),
            (r'^\]', ']'),

            # KEYWORDS
            (r'^\blet\b', 'LET'),
            (r'^\bif\b', 'IF'),
            (r'^\belse\b', 'ELSE'),
            (r'^\btrue\b', 'BOOLEAN'),
            (r'^\bfalse\b', 'BOOLEAN'),
            (r'^\bnull\b', 'NULL'),
            (r'^\bundefined\b', 'UNDEFINED'),
            (r'^\bdo\b', 'DO'),
            (r'^\bwhile\b', 'WHILE'),
            (r'^\bfor\b', 'FOR'),
            (r'^\bdef\b', 'DEF'),
            (r'^\breturn\b', 'RETURN'),
            (r'^\bbreak\b', 'BREAK'),
            (r'^\bcontinue\b', 'CONTINUE'),
            (r'^\bconst\b', 'CONST'),
            (r'^\bfunction\b', 'FUNCTION'),
            (r'^\bnew\b', 'NEW'),
            (r'^\bclass\b', 'CLASS'),
            (r'^\bthis\b', 'THIS'),
            (r'^\bsuper\b', 'SUPER'),
            (r'^\bextends\b', 'EXTENDS'),

            # NUMBERS
            (r'^\d+', 'NUMBER'),

            # IDENTIFIER
            (r'^[a-zA-Z_][a-zA-Z0-9_]*', 'IDENTIFIER'), 
            
            # STRINGS
            (r'^"(.+?)"', 'STRING'),
            (r"^'(.+?)'", 'STRING')
        ]

    def initialize(self, string):
        self._string = string
        self._cursor = 0

    def hasMoreTokens(self):
        return self._cursor < len(self._string)

    def getNextToken(self):
        if not self.hasMoreTokens():
            return None
        
        string = self._string[self._cursor:]

        for (regex, tokenType) in self.spec:
            value = self._match(string, regex)
            if value:
                self._cursor += len(value)
                if tokenType is None:
                    return self.getNextToken()
                return {
                    "type": tokenType,
                    "value": value
                }

        raise SyntaxError(f"Unexpected token: '{string[0]}' :: {string}")

    def _match(self, string, regex):
        match = re.match(regex, string)
        if match:
            return match.group()
        return None