import re

class Tokenizer:

    def __init__(self):
        self.spec = [
            # empty statement
            # (r'^\n', None),
            # semicolon
            (r'^;', ';'),
            # curly brackets
            (r'^\{', '{'),
            (r'^\}', '}'),
            # single line comments
            (r'^//.*', None),
            # multi line comments
            (r'^/\*[\s\S]*\*/', None),
            #whitespaces
            (r'^\s', None),
            #numbers
            (r'^\d+', 'NUMBER'),
            #strings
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