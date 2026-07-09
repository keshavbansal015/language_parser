# python -m unittest tests/test_parser.py

from tests.runner import asts

for ast in asts:
    print(ast)
