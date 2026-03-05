import argparse
import ast
from typing import *
import math
import sys

#<START>
from typing import List, Any


def filter_integers(values: List[Any]) -> List[int]:
    """ Filter given list of any python values only for integers
    >>> filter_integers(['a', 3.14, 5])
    [5]
    >>> filter_integers([1, 2, 3, 'abc', {}, []])
    [1, 2, 3]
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
        result = filter_integers(*input_args)
        print(repr(result))
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()