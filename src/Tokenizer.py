class Tokenizer:

    def initialize(self, string):
        self._string = string
        self._cursor = 0

    def hasMoreTokens(self):
        return self._cursor < len(self._string)

    def getNextToken(self):
        if not self.hasMoreTokens():
            return None
        
        string = self._string[self._cursor:]

        if (string[0].isdigit()):
            number = ""
            while(self._cursor < len(self._string) and string[self._cursor].isdigit()):
                number += string[self._cursor]
                self._cursor += 1
            return {
                "type": "NUMBER",
                "value": number
            }
        
        if (string[0] == '"'):
            string_token = ""
            self._cursor += 1
            while(self._cursor < len(self._string) and string[self._cursor] != '"'):
                string_token += string[self._cursor]
                self._cursor += 1
            self._cursor += 1
            return {
                "type": "STRING",
                "value": string_token
            }
        
        return None
