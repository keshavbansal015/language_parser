from asyncio import exceptions
import unittest
from src.Parser import Parser

class TestParser(unittest.TestCase):
    def setUp(self):
        self.maxDiff = None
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

    def test_unary_expression(self):
        program = "!2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "UnaryExpression",
                        "operator": "!",
                        "argument": {
                            "type": "NumericLiteral",
                            "value": 2
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_unary_expression_associativity(self):
        program = "!!2;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "UnaryExpression",
                        "operator": "!",
                        "argument": {
                            "type": "UnaryExpression",
                            "operator": "!",
                            "argument": {
                                "type": "NumericLiteral",
                                "value": 2
                            }
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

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


    def test_variable_declaration(self):
        program = "let x;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "VariableStatement",
                    "declarations": [
                        {
                            "type": "VariableDeclaration",
                            "id": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "init": None
                        }
                    ]
                }
            ]
        }   
        self.assertEqual(self.parser.parse(program), expected)

    def test_multiple_variable_declarations(self):
        program = "let x,y;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "VariableStatement",
                    "declarations": [
                        {
                            "type": "VariableDeclaration",
                            "id": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "init": None
                        },
                        {
                            "type": "VariableDeclaration",
                            "id": {
                                "type": "Identifier",
                                "name": "y"
                            },
                            "init": None
                        }
                    ]
                }
            ]
        }   
        self.assertEqual(self.parser.parse(program), expected)

    def test_variable_declaration_with_init(self):
        program = "let x = 10;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "VariableStatement",
                    "declarations": [
                        {
                            "type": "VariableDeclaration",
                            "id": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "init": {
                                "type": "NumericLiteral",
                                "value": 10
                            }
                        }
                    ]
                }
            ]
        }   
        self.assertEqual(self.parser.parse(program), expected)

    def test_variable_declaration_with_multiple_declarations_and_init(self):
        program = "let x, y = 10;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "VariableStatement",
                    "declarations": [
                        {
                            "type": "VariableDeclaration",
                            "id": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "init": None
                        },
                        {
                            "type": "VariableDeclaration",
                            "id": {
                                "type": "Identifier",
                                "name": "y"
                            },
                            "init": {
                                "type": "NumericLiteral",
                                "value": 10
                            }
                        }
                    ]
                }
            ]
        }   
        self.assertEqual(self.parser.parse(program), expected)


    def test_if_statement(self):
        program = "if (x) { x=0; } else { x+=1; }"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "IfStatement",
                    "test": {
                        "type": "Identifier",
                        "name": "x"
                    },
                    "consequent": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "=",
                                    "left": {
                                        "type": "Identifier",
                                        "name": "x"
                                    },
                                    "right": {
                                        "type": "NumericLiteral",
                                        "value": 0
                                    }
                                }
                            }
                        ]
                    },
                    "alternate": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "+=",
                                    "left": {
                                        "type": "Identifier",
                                        "name": "x"
                                    },
                                    "right": {
                                        "type": "NumericLiteral",
                                        "value": 1
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        }   
        self.assertEqual(self.parser.parse(program), expected)


    def test_if_statement_without_else(self):
        program = "if (x) { x=0; }"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "IfStatement",
                    "test": {
                        "type": "Identifier",
                        "name": "x"
                    },
                    "consequent": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "=",
                                    "left": {
                                        "type": "Identifier",
                                        "name": "x"
                                    },
                                    "right": {
                                        "type": "NumericLiteral",
                                        "value": 0
                                    }
                                }
                            }
                        ]
                    },
                    "alternate": None
                }
            ]
        }   
        self.assertEqual(self.parser.parse(program), expected)

    def test_if_statement_without_else_and_braces(self):
        program = "if (x) x=0;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "IfStatement",
                    "test": {
                        "type": "Identifier",
                        "name": "x"
                    },
                    "consequent": {
                        "type": "ExpressionStatement",
                        "expression": {
                            "type": "AssignmentExpression",
                            "operator": "=",
                            "left": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "right": {
                                "type": "NumericLiteral",
                                "value": 0
                            }
                        }
                    },
                    "alternate": None
                }
            ]
        }   
        self.assertEqual(self.parser.parse(program), expected)

    def test_nested_if_statement(self):
        program = "if (x) { if (y) { x=1; } }"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "IfStatement",
                    "test": {
                        "type": "Identifier",
                        "name": "x"
                    },
                    "consequent": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "IfStatement",
                                "test": {
                                    "type": "Identifier",
                                    "name": "y"
                                },
                                "consequent": {
                                    "type": "BlockStatement",
                                    "body": [
                                        {
                                            "type": "ExpressionStatement",
                                            "expression": {
                                                "type": "AssignmentExpression",
                                                "operator": "=",
                                                "left": {
                                                    "type": "Identifier",
                                                    "name": "x"
                                                },
                                                "right": {
                                                    "type": "NumericLiteral",
                                                    "value": 1
                                                }
                                            }
                                        }
                                    ]
                                },
                                "alternate": None
                            }
                        ]
                    },
                    "alternate": None
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_relational_expression(self):
        program = "x < y;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "Identifier",
                            "name": "y"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_relational_expression_with_parentheses(self):
        program = "(x) < (y);"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "ParenthesizedExpression",
                            "expression": {
                                "type": "Identifier",
                                "name": "x"
                            }
                        },
                        "right": {
                            "type": "ParenthesizedExpression",
                            "expression": {
                                "type": "Identifier",
                                "name": "y"
                            }
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_relational_expression_with_parentheses_2(self):
        program = "((x)) < ((y));"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "ParenthesizedExpression",
                            "expression": {
                                "type": "ParenthesizedExpression",
                                "expression": {
                                    "type": "Identifier",
                                    "name": "x"
                                }
                            }
                        },
                        "right": {
                            "type": "ParenthesizedExpression",
                            "expression": {
                                "type": "ParenthesizedExpression",
                                "expression": {
                                    "type": "Identifier",
                                    "name": "y"
                                }
                            }
                        }
                    }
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

    def test_empty_statement_with_semicolon_after_block(self):
        program = "{};"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "BlockStatement",
                    "body": []
                },
                {
                    "type": "EmptyStatement"
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_relational_with_additive(self):
        program = "x < y + z;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "BinaryExpression",
                            "operator": "+",
                            "left": {
                                "type": "Identifier",
                                "name": "y"
                            },
                            "right": {
                                "type": "Identifier",
                                "name": "z"
                            }
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_relational_with_additive_and_parentheses(self):
        program = "x < (y + z);"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "ParenthesizedExpression",
                            "expression": {
                                "type": "BinaryExpression",
                                "operator": "+",
                                "left": {
                                    "type": "Identifier",
                                    "name": "y"
                                },
                                "right": {
                                    "type": "Identifier",
                                    "name": "z"
                                }
                            }
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_relational_with_additive_and_parentheses_2(self):
        program = "(x + y) < z;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "ParenthesizedExpression",
                            "expression": {
                                "type": "BinaryExpression",
                                "operator": "+",
                                "left": {
                                    "type": "Identifier",
                                    "name": "x"
                                },
                                "right": {
                                    "type": "Identifier",
                                    "name": "y"
                                }
                            }
                        },
                        "right": {
                            "type": "Identifier",
                            "name": "z"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_equality_expression(self):
        program = "x == y;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "==",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "Identifier",
                            "name": "y"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_equality_with_relational(self):
        program = "x == y < z;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "==",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "BinaryExpression",
                            "operator": "<",
                            "left": {
                                "type": "Identifier",
                                "name": "y"
                            },
                            "right": {
                                "type": "Identifier",
                                "name": "z"
                            }
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_equality_with_relational_2(self):
        program = "x != y > z;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "!=",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "BinaryExpression",
                            "operator": ">",
                            "left": {
                                "type": "Identifier",
                                "name": "y"
                            },
                            "right": {
                                "type": "Identifier",
                                "name": "z"
                            }
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_boolean_literal_true(self):
        program = "true;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BooleanLiteral",
                        "value": True
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_boolean_literal_false(self):
        program = "false;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BooleanLiteral",
                        "value": False
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_boolean_with_relational(self):
        program = "true < false;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "BooleanLiteral",
                            "value": True
                        },
                        "right": {
                            "type": "BooleanLiteral",
                            "value": False
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_boolean_with_relational_and_equality(self):
        program = "x > 0 == false;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "==",
                        "left": {
                            "type": "BinaryExpression",
                            "operator": ">",
                            "left": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "right": {
                                "type": "NumericLiteral",
                                "value": 0
                            }
                        },
                        "right": {
                            "type": "BooleanLiteral",
                            "value": False
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_null_literal(self):
        program = "null;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "NullLiteral",
                        "value": None
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_undefined_literal(self):
        program = "undefined;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "UndefinedLiteral",
                        "value": None
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_null_with_relational_and_equality(self):
        program = "x > null == false;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "==",
                        "left": {
                            "type": "BinaryExpression",
                            "operator": ">",
                            "left": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "right": {
                                "type": "NullLiteral",
                                "value": None
                            }
                        },
                        "right": {
                            "type": "BooleanLiteral",
                            "value": False
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_undefined_with_relational_and_equality(self):
        program = "x > undefined == false;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "==",
                        "left": {
                            "type": "BinaryExpression",
                            "operator": ">",
                            "left": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "right": {
                                "type": "UndefinedLiteral",
                                "value": None
                            }
                        },
                        "right": {
                            "type": "BooleanLiteral",
                            "value": False
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_logical_and(self):
        program = "x && y;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "&&",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "Identifier",
                            "name": "y"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_logical_or(self):
        program = "x || y;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "||",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "Identifier",
                            "name": "y"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_logical_not(self):
        program = "!x;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "UnaryExpression",
                        "operator": "!",
                        "argument": {
                            "type": "Identifier",
                            "name": "x"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_logical_and_with_equality(self):
        program = "x == y && z > 1;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "BinaryExpression",
                        "operator": "&&",
                        "left": {
                            "type": "BinaryExpression",
                            "operator": "==",
                            "left": {
                                "type": "Identifier",
                                "name": "x"
                            },
                            "right": {
                                "type": "Identifier",
                                "name": "y"
                            }
                        },
                        "right": {
                            "type": "BinaryExpression",
                            "operator": ">",
                            "left": {
                                "type": "Identifier",
                                "name": "z"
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


    def test_minus_unary_expression(self):
        program = "-x;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "UnaryExpression",
                        "operator": "-",
                        "argument": {
                            "type": "Identifier",
                            "name": "x"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_increment_unary_expression(self):
        program = "++x;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "UnaryExpression",
                        "operator": "++",
                        "argument": {
                            "type": "Identifier",
                            "name": "x"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_while_loop(self):
        program = "while (x>10) {x-=1;}"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "WhileStatement",
                    "test": {
                        "type": "BinaryExpression",
                        "operator": ">",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 10
                        }
                    },
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "-=",
                                    "left": {
                                        "type": "Identifier",
                                        "name": "x"
                                    },
                                    "right": {
                                        "type": "NumericLiteral",
                                        "value": 1
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_do_while(self):
        program = "do {x++;} while (x>10);"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "DoWhileStatement",
                    "test": {
                        "type": "BinaryExpression",
                        "operator": ">",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 10
                        }
                    },
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "UnaryExpression",
                                    "operator": "++",
                                    "argument": {
                                        "type": "Identifier",
                                        "name": "x"
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_for_loop(self):
        program = "for (let x = 0; x < 10; x++) {y++;}"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ForStatement",
                    "init": {
                        "type": "VariableStatement",
                        "declarations": [
                            {
                                "type": "VariableDeclaration",
                                "id": {
                                    "type": "Identifier",
                                    "name": "x"
                                },
                                "init": {
                                    "type": "NumericLiteral",
                                    "value": 0
                                }
                            }
                        ]
                    },
                    "test": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 10
                        }
                    },
                    "update": {
                        "type": "UnaryExpression",
                        "operator": "++",
                        "argument": {
                            "type": "Identifier",
                            "name": "x"
                        }
                    },
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "UnaryExpression",
                                    "operator": "++",
                                    "argument": {
                                        "type": "Identifier",
                                        "name": "y"
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_multiple_declarations_for_loop(self):
        program = "for (let x = 0, y = 1; x < 10; x++) {y++;}"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ForStatement",
                    "init": {
                        "type": "VariableStatement",
                        "declarations": [
                            {
                                "type": "VariableDeclaration",
                                "id": {
                                    "type": "Identifier",
                                    "name": "x"
                                },
                                "init": {
                                    "type": "NumericLiteral",
                                    "value": 0
                                }
                            },
                            {
                                "type": "VariableDeclaration",
                                "id": {
                                    "type": "Identifier",
                                    "name": "y"
                                },
                                "init": {
                                    "type": "NumericLiteral",
                                    "value": 1
                                }
                            }
                        ]
                    },
                    "test": {
                        "type": "BinaryExpression",
                        "operator": "<",
                        "left": {
                            "type": "Identifier",
                            "name": "x"
                        },
                        "right": {
                            "type": "NumericLiteral",
                            "value": 10
                        }
                    },
                    "update": {
                        "type": "UnaryExpression",
                        "operator": "++",
                        "argument": {
                            "type": "Identifier",
                            "name": "x"
                        }
                    },
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "UnaryExpression",
                                    "operator": "++",
                                    "argument": {
                                        "type": "Identifier",
                                        "name": "y"
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_function_declaration(self):
        program = "def func(a): return a + 1;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "FunctionDeclaration",
                    "name": "func",
                    "params": [
                        {
                            "type": "Identifier",
                            "name": "a"
                        }
                    ],
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ReturnStatement",
                                "argument": {
                                    "type": "BinaryExpression",
                                    "operator": "+",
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
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_multiple_parameters(self):
        program = "def func(a, b): return a + b;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "FunctionDeclaration",
                    "name": "func",
                    "params": [
                        {
                            "type": "Identifier",
                            "name": "a"
                        },
                        {
                            "type": "Identifier",
                            "name": "b"
                        }
                    ],
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ReturnStatement",
                                "argument": {
                                    "type": "BinaryExpression",
                                    "operator": "+",
                                    "left": {
                                        "type": "Identifier",
                                        "name": "a"
                                    },
                                    "right": {
                                        "type": "Identifier",
                                        "name": "b"
                                    }
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_function_no_parameters(self):
        program = "def func(): return 1;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "FunctionDeclaration",
                    "name": "func",
                    "params": [],
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ReturnStatement",
                                "argument": {
                                    "type": "NumericLiteral",
                                    "value": 1
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_function_no_parameters_no_semicolon_block_body(self):
        program = "def func() { return 1; }"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "FunctionDeclaration",
                    "name": "func",
                    "params": [],
                    "body": {
                        "type": "BlockStatement",
                        "body": [
                            {
                                "type": "ReturnStatement",
                                "argument": {
                                    "type": "NumericLiteral",
                                    "value": 1
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_member_expression(self):
        program = "a.b"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "MemberExpression",
                        "computed": False,
                        "object": {
                            "type": "Identifier",
                            "name": "a"
                        },
                        "property": {
                            "type": "Identifier",
                            "name": "b"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_member_expression_nested(self):
        program = "a.b.c"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "MemberExpression",
                        "computed": False,
                        "object": {
                            "type": "MemberExpression",
                            "computed": False,
                            "object": {
                                "type": "Identifier",
                                "name": "a"
                            },
                            "property": {
                                "type": "Identifier",
                                "name": "b"
                            }
                        },
                        "property": {
                            "type": "Identifier",
                            "name": "c"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_member_expression_with_array_access(self):
        program = "a[0]"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "MemberExpression",
                        "computed": True,
                        "object": {
                            "type": "Identifier",
                            "name": "a"
                        },
                        "property": {
                            "type": "NumericLiteral",
                            "value": 0
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_member_expression_with_property_access(self):
        program = "a.b[0]"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "MemberExpression",
                        "computed": True,
                        "object": {
                            "type": "MemberExpression",
                            "computed": False,
                            "object": {
                                "type": "Identifier",
                                "name": "a"
                            },
                            "property": {
                                "type": "Identifier",
                                "name": "b"
                            }
                        },
                        "property": {
                            "type": "NumericLiteral",
                            "value": 0
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_member_expression_with_array_access_nested(self):
        program = "a[0][1]"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "MemberExpression",
                        "computed": True,
                        "object": {
                            "type": "MemberExpression",
                            "computed": True,
                            "object": {
                                "type": "Identifier",
                                "name": "a"
                            },
                            "property": {
                                "type": "NumericLiteral",
                                "value": 0
                            }
                        },
                        "property": {
                            "type": "NumericLiteral",
                            "value": 1
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_member_expression_with_property_access_nested(self):
        program = "a.b.c[0]"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "MemberExpression",
                        "computed": True,
                        "object": {
                            "type": "MemberExpression",
                            "computed": False,
                            "object": {
                                "type": "MemberExpression",
                                "computed": False,
                                "object": {
                                    "type": "Identifier",
                                    "name": "a"
                                },
                                "property": {
                                    "type": "Identifier",
                                    "name": "b"
                                }
                            },
                            "property": {
                                "type": "Identifier",
                                "name": "c"
                            }
                        },
                        "property": {
                            "type": "NumericLiteral",
                            "value": 0
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_member_expression_with_array_access_nested_assignment(self):
        program = "a[0][1] = 3;"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "AssignmentExpression",
                        "operator": "=",
                        "left": {
                            "type": "MemberExpression",
                            "computed": True,
                            "object": {
                                "type": "MemberExpression",
                                "computed": True,
                                "object": {
                                    "type": "Identifier",
                                    "name": "a"
                                },
                                "property": {
                                    "type": "NumericLiteral",
                                    "value": 0
                                }
                            },
                            "property": {
                                "type": "NumericLiteral",
                                "value": 1
                            }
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


    def test_function_call(self):
        program = "foo(x);"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "CallExpression",
                        "callee": {
                            "type": "Identifier",
                            "name": "foo"
                        },
                        "arguments": [
                            {
                                "type": "Identifier",
                                "name": "x"
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_function_call_with_multiple_arguments(self):
        program = "foo(x, y, z);"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "CallExpression",
                        "callee": {
                            "type": "Identifier",
                            "name": "foo"
                        },
                        "arguments": [
                            {
                                "type": "Identifier",
                                "name": "x"
                            },
                            {
                                "type": "Identifier",
                                "name": "y"
                            },
                            {
                                "type": "Identifier",
                                "name": "z"
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_function_call_with_parenthesized_expression(self):
        program = "foo((x + y) * z);"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "CallExpression",
                        "callee": {
                            "type": "Identifier",
                            "name": "foo"
                        },
                        "arguments": [
                            {
                                "type": "BinaryExpression",
                                "operator": "*",
                                "left": {
                                    "type": "ParenthesizedExpression",
                                    "expression": {
                                        "type": "BinaryExpression",
                                        "operator": "+",
                                        "left": {
                                            "type": "Identifier",
                                            "name": "x"
                                        },
                                        "right": {
                                            "type": "Identifier",
                                            "name": "y"
                                        }
                                    }
                                },
                                "right": {
                                    "type": "Identifier",
                                    "name": "z"
                                }
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_chained_function_call(self):
        program = "a.b.c(x, y)(z);"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "CallExpression",
                        "callee": {
                            "type": "CallExpression",
                            "callee": {
                                "type": "MemberExpression",
                                "computed": False,
                                "object": {
                                    "type": "MemberExpression",
                                    "computed": False,
                                    "object": {
                                        "type": "Identifier",
                                        "name": "a"
                                    },
                                    "property": {
                                        "type": "Identifier",
                                        "name": "b"
                                    }
                                },
                                "property": {
                                    "type": "Identifier",
                                    "name": "c"
                                }
                            },
                            "arguments": [
                                {
                                    "type": "Identifier",
                                    "name": "x"
                                },
                                {
                                    "type": "Identifier",
                                    "name": "y"
                                }
                            ]
                        },
                        "arguments": [
                            {
                                "type": "Identifier",
                                "name": "z"
                            }
                        ]
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_chained_function_call_with_member_access(self):
        program = "a.b.c(x, y)[z];"
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "MemberExpression",
                        "computed": True,
                        "object": {
                            "type": "CallExpression",
                            "callee": {
                                "type": "MemberExpression",
                                "computed": False,
                                "object": {
                                    "type": "MemberExpression",
                                    "computed": False,
                                    "object": {
                                        "type": "Identifier",
                                        "name": "a"
                                    },
                                    "property": {
                                        "type": "Identifier",
                                        "name": "b"
                                    }
                                },
                                "property": {
                                    "type": "Identifier",
                                    "name": "c"
                                }
                            },
                            "arguments": [
                                {
                                    "type": "Identifier",
                                    "name": "x"
                                },
                                {
                                    "type": "Identifier",
                                    "name": "y"
                                }
                            ]
                        },
                        "property": {
                            "type": "Identifier",
                            "name": "z"
                        }
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_class_declaration(self):
        program = """class MyClass {
            constructor() {}
            method() {}
        }"""
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ClassDeclaration",
                    "name": "MyClass",
                    "constructor": {
                        "type": "FunctionDeclaration",
                        "name": "constructor",
                        "params": [],
                        "body": []
                    },
                    "methods": [
                        {
                            "type": "FunctionDeclaration",
                            "name": "method",
                            "params": [],
                            "body": []
                        }
                    ]
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

    def test_class_with_fields_and_methods(self):
        program = """
        class Person {
            constructor(name, age) {
                this.name = name;
                this.age = age;
            }

            sayHello() {
                console.log("hello");
            }
        }
        """
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ClassDeclaration",
                    "name": "Person",
                    "constructor": {
                        "type": "FunctionDeclaration",
                        "name": "constructor",
                        "params": [
                            {
                                "type": "Identifier",
                                "name": "name"
                            },
                            {
                                "type": "Identifier",
                                "name": "age"
                            }
                        ],
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "=",
                                    "left": {
                                        "type": "MemberExpression",
                                        "object": {
                                            "type": "ThisExpression"
                                        },
                                        "property": {
                                            "type": "Identifier",
                                            "name": "name"
                                        },
                                        "computed": False
                                    },
                                    "right": {
                                        "type": "Identifier",
                                        "name": "name"
                                    }
                                }
                            },
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "=",
                                    "left": {
                                        "type": "MemberExpression",
                                        "object": {
                                            "type": "ThisExpression"
                                        },
                                        "property": {
                                            "type": "Identifier",
                                            "name": "age"
                                        },
                                        "computed": False
                                    },
                                    "right": {
                                        "type": "Identifier",
                                        "name": "age"
                                    }
                                }
                            }
                        ]
                    },
                    "methods": [
                        {
                            "type": "FunctionDeclaration",
                            "name": "sayHello",
                            "params": [],
                            "body": [
                                {
                                    "type": "ExpressionStatement",
                                    "expression": {
                                        "type": "CallExpression",
                                        "callee": {
                                            "type": "MemberExpression",
                                            "object": {
                                                "type": "Identifier",
                                                "name": "console"
                                            },
                                            "property": {
                                                "type": "Identifier",
                                                "name": "log"
                                            },
                                            "computed": False
                                        },
                                        "arguments": [
                                            {
                                                "type": "StringLiteral",
                                                "value": "hello"
                                            }
                                        ]
                                    }
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_child_class(self):
        program = """
        class Animal {
            constructor(name) {
                this.name = name;
            }

            speak() {
                console.log("noise");
            }
        }

        class Cat extends Animal {
            constructor(name, lives) {
                super(name);
                this.lives = lives;
            }

            speak() {
                console.log("meow");
            }
        }

        """
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "ClassDeclaration",
                    "name": "Animal",
                    "constructor": {
                        "type": "FunctionDeclaration",
                        "name": "constructor",
                        "params": [
                            {
                                "type": "Identifier",
                                "name": "name"
                            }
                        ],
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "=",
                                    "left": {
                                        "type": "MemberExpression",
                                        "object": {
                                            "type": "ThisExpression"
                                        },
                                        "property": {
                                            "type": "Identifier",
                                            "name": "name"
                                        },
                                        "computed": False
                                    },
                                    "right": {
                                        "type": "Identifier",
                                        "name": "name"
                                    }
                                }
                            }
                        ]
                    },
                    "methods": [
                        {
                            "type": "FunctionDeclaration",
                            "name": "speak",
                            "params": [],
                            "body": [
                                {
                                    "type": "ExpressionStatement",
                                    "expression": {
                                        "type": "CallExpression",
                                        "callee": {
                                            "type": "MemberExpression",
                                            "object": {
                                                "type": "Identifier",
                                                "name": "console"
                                            },
                                            "property": {
                                                "type": "Identifier",
                                                "name": "log"
                                            },
                                            "computed": False
                                        },
                                        "arguments": [
                                            {
                                                "type": "StringLiteral",
                                                "value": "noise"
                                            }
                                        ]
                                    }
                                }
                            ]
                        }
                    ]
                },
                {
                    "type": "ClassDeclaration",
                    "name": "Cat",
                    "superClass": {
                        "type": "Identifier",
                        "name": "Animal"
                    },
                    "constructor": {
                        "type": "FunctionDeclaration",
                        "name": "constructor",
                        "params": [
                            {
                                "type": "Identifier",
                                "name": "name"
                            },
                            {
                                "type": "Identifier",
                                "name": "lives"
                            }
                        ],
                        "body": [
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "CallExpression",
                                    "callee": {
                                        "type": "Super"
                                    },
                                    "arguments": [
                                        {
                                            "type": "Identifier",
                                            "name": "name"
                                        }
                                    ]
                                }
                            },
                            {
                                "type": "ExpressionStatement",
                                "expression": {
                                    "type": "AssignmentExpression",
                                    "operator": "=",
                                    "left": {
                                        "type": "MemberExpression",
                                        "object": {
                                            "type": "ThisExpression"
                                        },
                                        "property": {
                                            "type": "Identifier",
                                            "name": "lives"
                                        },
                                        "computed": False
                                    },
                                    "right": {
                                        "type": "Identifier",
                                        "name": "lives"
                                    }
                                }
                            }
                        ]
                    },
                    "methods": [
                        {
                            "type": "FunctionDeclaration",
                            "name": "speak",
                            "params": [],
                            "body": [
                                {
                                    "type": "ExpressionStatement",
                                    "expression": {
                                        "type": "CallExpression",
                                        "callee": {
                                            "type": "MemberExpression",
                                            "object": {
                                                "type": "Identifier",
                                                "name": "console"
                                            },
                                            "property": {
                                                "type": "Identifier",
                                                "name": "log"
                                            },
                                            "computed": False
                                        },
                                        "arguments": [
                                            {
                                                "type": "StringLiteral",
                                                "value": "meow"
                                            }
                                        ]
                                    }
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)


    def test_class_object_instantiation(self):
        program = """
        let p = new Person();
        p.speak();
        """
        expected = {
            "type": "Program",
            "body": [
                {
                    "type": "VariableStatement",
                    "declarations": [
                        {
                            "type": "VariableDeclaration",
                            "id": {
                                "type": "Identifier",
                                "name": "p"
                            },
                            "init": {
                                "type": "NewExpression",
                                "callee": {
                                    "type": "Identifier",
                                    "name": "Person"
                                },
                                "arguments": []
                            }
                        }
                    ]
                },
                {
                    "type": "ExpressionStatement",
                    "expression": {
                        "type": "CallExpression",
                        "callee": {
                            "type": "MemberExpression",
                            "object": {
                                "type": "Identifier",
                                "name": "p"
                            },
                            "property": {
                                "type": "Identifier",
                                "name": "speak"
                            },
                            "computed": False
                        },
                        "arguments": []
                    }
                }
            ]
        }
        self.assertEqual(self.parser.parse(program), expected)

if __name__ == "__main__":
    unittest.main()
    




