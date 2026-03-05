import argparse
import ast
from typing import *
import math
import sys

#<START>
from typing import List


def separate_paren_groups(paren_string: str) -> List[str]:
    """ Input to this function is a string containing multiple groups of nested parentheses. Your goal is to
    separate those group into separate strings and return the list of those.
    Separate groups are balanced (each open brace is properly closed) and not nested within each other
    Ignore any spaces in the input string.
    >>> separate_paren_groups('( ) (( )) (( )( ))')
    ['()', '(())', '(()())']
    """

#<STOP>

def main():
    parser = argparse.ArgumentParser(description="EvalPlus Problem Runner")
    parser.add_argument("inputs", type=str, help="String representation of arguments list (e.g. '[1, 2]')")
    args = parser.parse_args()
    try:
        # Parse the string input back into a Python list of arguments
        # This matches the logic of your example's 'parse_dependency_string' but for general Python literals
        input_args = ast.literal_eval(args.inputs)
        
        if not isinstance(input_args, (list, tuple)):
            # Fallback if a single item is passed without brackets
            input_args = [input_args]
            
        # Execute the entry point with unpacked arguments
        result = separate_paren_groups(*input_args)
        print(repr(result))
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()