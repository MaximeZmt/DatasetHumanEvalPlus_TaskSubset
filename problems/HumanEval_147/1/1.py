import argparse
import ast
from typing import *
import math
import sys

#<START>
def get_max_triples(n):
    """
    You are given a positive integer n. You have to create an integer array a of length n.
        For each i (1 ≤ i ≤ n), the value of a[i] = i * i - i + 1.
        Return the number of triples (a[i], a[j], a[k]) of a where i < j < k, 
    and a[i] + a[j] + a[k] is a multiple of 3.

    Example :
        Input: n = 5
        Output: 1
        Explanation: 
        a = [1, 3, 7, 13, 21]
        The only valid triple is (1, 7, 13).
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
        result = get_max_triples(*input_args)
        print(repr(result))
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()