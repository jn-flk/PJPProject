from antlr4 import *
from compiler.ProjektLexer import ProjektLexer
from compiler.ProjektParser import ProjektParser
from compiler.TypeCheckerVisitor import TypeCheckerVisitor
from compiler.CodeGeneratorVisitor import CodeGeneratorVisitor
from compiler.ErrorHandler import Errors

from interpreter.main import VirtualMachine

def main():
    with open("input.txt", "r") as file:
        input_text = file.read()
    input_stream = InputStream(input_text)
    lexer = ProjektLexer(input_stream)
    tokens = CommonTokenStream(lexer)
    parser = ProjektParser(tokens)
    errors = Errors()
    tree = parser.prog()

    if parser.getNumberOfSyntaxErrors() != 0:
        print("program closed with Syntax errors")
        return

    visitor = TypeCheckerVisitor(errors)
    visitor.visit(tree)

    if not errors.is_valid():
        print("program closed with Type errors")
        return
    
    visitor2 = CodeGeneratorVisitor()
    visitor2.visit(tree)

    code = []
    with open("output.txt", "r") as file:
        for line in file.read().splitlines():
            if line.strip():
                code.append(line.split(" ", 2))
    
    vm = VirtualMachine(code)
    vm.run()

if __name__ == '__main__':
    main()
