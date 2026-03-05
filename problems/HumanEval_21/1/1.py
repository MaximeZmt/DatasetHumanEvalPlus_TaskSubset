import argparse
import ast
from typing import *
import math
import sys

#<START>
from typing import List


def rescale_to_unit(numbers: List[float]) -> List[float]:
    """ Given list of numbers (of at least two elements), apply a linear transform to that list,
    such that the smallest number will become 0 and the largest will become 1
    >>> rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    [0.0, 0.25, 0.5, 0.75, 1.0]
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
        result = rescale_to_unit(*input_args)
        print(repr(result))
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()