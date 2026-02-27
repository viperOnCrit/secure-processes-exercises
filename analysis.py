import ast
import calc
#method/class to extract the parse tree for `calc.py` that uses the [ast](https://docs.python.org/3/library/ast.html) library
def parseTree():
    return ast.parse(calc.simpleCalculator(v1, v2, operation))
#method to parse assignments for the parse tree 
#method to extract assignment operations 
#method to generate the flow 
#usage of data structures

print(parseTree)