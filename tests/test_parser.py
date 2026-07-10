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

    # def test_invalid_literal_syntax_error(self):
    #     with self.assertRaises(SyntaxError):
    #         self.parser.parse("asdasda")

    def test_multiple_statements(self):
        program = "1;2;3;"
        expected = {
            'type': 'Program', 
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 1}
                },
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 2}
                },
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 3}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_multiple_statements_with_comments(self):
        program = "1; // comment\n 2;\n /* comment */ 3;"
        expected = {
            'type': 'Program', 
            'body': [
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 1}
                },
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 2}
                },
                {
                    'type': 'ExpressionStatement', 
                    'expression': {'type': 'NumericLiteral', 'value': 3}
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_empty_block(self):
        program = """
        {
        }
        """
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "BlockStatement",
                    "body": []
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_block_statement(self):
        program = """{
            42;
        }"""
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "BlockStatement",
                    "body": [
                        {
                            "type": "ExpressionStatement",
                            "expression": {
                                "type": "NumericLiteral",
                                "value": 42
                            }
                        }
                    ]
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_block_statement_with_statement(self):
        program = "{}"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "BlockStatement",
                    "body": []
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_nested_block(self):
        program = "{ { 2; } }"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "BlockStatement",
                    "body": [
                        {
                            "type": "BlockStatement",
                            "body": [
                                {
                                    "type": "ExpressionStatement",
                                    "expression": {
                                        "type": "NumericLiteral",
                                        "value": 2
                                    }
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)
        
    def test_empty_statement(self):
        program = ";"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "EmptyStatement"
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_additive_expression(self):
        program = "1 + 2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "+",
                        "left": {
                            "type": "NumericLiteral",
                            "value": 1
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 2
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_additive_expression_associativity(self):
        program = "1 - 2 + 2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "+",
                        "left": {
                            "type": "BinaryExpression",
                            "operator": "-",
                            "left": {
                                "type": "NumericLiteral",
                                "value": 1
                            },
                            "right": {
                                "type": "NumericLiteral",
                                "value": 2
                            }
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 2
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_multiplicative_expression(self):
        program = "2 * 3;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "*",
                        "left": {
                            "type": "NumericLiteral",
                            "value": 2
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 3
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_multiplicative_expression_associativity(self):
        program = "2 * 3 / 2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "/",
                        "left": {
                            "type": "BinaryExpression",
                            "operator": "*",
                            "left": {
                                "type": "NumericLiteral",
                                "value": 2
                            },
                            "right": {
                                "type": "NumericLiteral",
                                "value": 3
                            }
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 2
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_multiplicative_expression_with_additive_operator(self):
        program = "2 * 3 + 2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "+",
                        "left": {
                            "type": "BinaryExpression",
                            "operator": "*",
                            "left": {
                                "type": "NumericLiteral",
                                "value": 2
                            },
                            "right": {
                                "type": "NumericLiteral",
                                "value": 3
                            }
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 2
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    # def test_unary_expression(self):
    #     program = "!2;"
    #     expected = {
    #         "type": "Program",
    #         "body": [
    #             {
    #                 "type": "ExpressionStatement",
    #                 "expression": {
    #                     "type": "UnaryExpression",
    #                     "operator": "!",
    #                     "right": {
    #                         "type": "NumericLiteral",
    #                         "value": 2
    #                     }
    #                 }
    #             }
    #         ]
    #     }
    #     self.assertEqual(self.parser.parse(program), expected)

    # def test_unary_expression_associativity(self):
    #     program = "!!2;"
    #     expected = {
    #         "type": "Program",
    #         "body": [
    #             {
    #                 "type": "ExpressionStatement",
    #                 "expression": {
    #                     "type": "UnaryExpression",
    #                     "operator": "!",
    #                     "right": {
    #                         "type": "UnaryExpression",
    #                         "operator": "!",
    #                         "right": {
    #                             "type": "NumericLiteral",
    #                             "value": 2
    #                         }
    #                     }
    #                 }
    #             }
    #         ]
    #     }
    #     self.assertEqual(self.parser.parse(program), expected)

    def test_assignment_operator(self):
        program = "a = 1;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "AssignmentExpression",
                        "operator": "=",
                        "left": {
                            "type": "Identifier",
                            "name": "a"
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 1
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_multiplicative_assignment_operator(self):
        program = "a *= 2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "AssignmentExpression",
                        "operator": "*=",
                        "left": {
                            "type": "Identifier",
                            "name": "a"
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 2
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_complex_assignment_operator(self):
        program = "a += 2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "AssignmentExpression",
                        "operator": "+=",
                        "left": {
                            "type": "Identifier",
                            "name": "a"
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 2
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_chained_assignment(self):
        program = "a = b = 1;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "AssignmentExpression",
                        "operator": "=",
                        "left": {
                            "type": "Identifier",
                            "name": "a"
                        },
                        "right": {
                            "type": "AssignmentExpression",
                            "operator": "=",
                            "left": {
                                "type": "Identifier",
                                "name": "b"
                            },
                            "right": {
                                "type": "NumericLiteral",
                                "value": 1
                            }
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

if __name__ == "__main__":
    unittest.main()
