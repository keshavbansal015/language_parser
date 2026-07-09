import unittest
from src.Parser import Parser

class TestParser(unittest.TestCase):
    def setUp(self):
        self.parser = Parser()

    def test_numeric_literal(self):
        program = "42;"
        expected = {
            'type': 'Program',
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 42}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_string_literal_double_quotes(self):
        program = '"hello";'
        expected = {
            'type': 'Program', 
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'StringLiteral', 'value': 'hello'}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_string_literal_single_quotes(self):
        program = "'world';"
        expected = {
            'type': 'Program', 
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'StringLiteral', 'value': 'world'}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_whitespace_ignoring(self):
        program = "   123;   "
        expected = {
            'type': 'Program', 
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 123}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_single_line_comment(self):
        program = """
        // this is a comment
        42;
        """
        expected = {
            'type': 'Program', 
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 42}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_multi_line_comment(self):
        program = "/* comment */ 'hello';"
        expected = {
            'type': 'Program', 
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'StringLiteral', 'value': 'hello'}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_invalid_literal_syntax_error(self):
        with self.assertRaises(SyntaxError):
            self.parser.parse("asdasda")

if __name__ == "__main__":
    unittest.main()
