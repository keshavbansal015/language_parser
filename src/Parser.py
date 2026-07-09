


class Parser:
    """
    Parses a strig into an AST.
    """
    def parse(self, string):
        """
        Main entry point

        Program
            : NumericLiteral
            ; 
        """
        return self.Program(string)

    def Program(self, string):
        return self.NumericLiteral(string)

    def NumericLiteral(self, string):
        return {
            "type": 'NumericLiteral',
            "value": int(string)
        }