import argparse
import ast
from typing import *
import math
import sys

#<START>
from typing import List


def below_zero(operations: List[int]) -> bool:
    """ You're given a list of deposit and withdrawal operations on a bank account that starts with
    zero balance. Your task is to detect if at any point the balance of account fallls below zero, and
    at that point function should return True. Otherwise it should return False.
    >>> below_zero([1, 2, 3])
    False
    >>> below_zero([1, 2, -4, 5])
    True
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
        result = below_zero(*input_args)
        print(repr(result))
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()