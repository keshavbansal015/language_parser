import argparse
import sys
import json
from src.Parser import Parser

def main():
    arg_parser = argparse.ArgumentParser(
        description="CLI for the Language Parser."
    )
    
    group = arg_parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        '-e', '--eval', 
        help="Parse an expression string directly."
    )
    group.add_argument(
        '-f', '--file', 
        help="Path to a file containing the source code to parse."
    )
    
    arg_parser.add_argument(
        '-o', '--format',
        choices=['json', 'str', 'raw'],
        default='json',
        help="Output format: json (default pretty-printed AST), str (string representation), or raw (raw Python object)."
    )

    args = arg_parser.parse_args()
    parser = Parser()
    
    try:
        if args.eval:
            ast = parser.parseExpression(args.eval)
        else:
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
            ast = parser.parse(content)
            
        if args.format == 'json':
            print(json.dumps(ast, indent=2))
        elif args.format == 'str':
            print(str(ast))
        else:
            print(ast)
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()