from antlr4 import *
from generated.WhileLangLexer import WhileLangLexer
from generated.WhileLangParser import WhileLangParser
from semantic_analyzer.SemanticVisitor import SemanticVisitor

def main():
    input_stream = FileStream("input.txt")
    lexer = WhileLangLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = WhileLangParser(stream)

    tree = parser.program()
    print("Análisis sintáctico completado.")

    visitor = SemanticVisitor()
    visitor.visit(tree)

    print("Análisis semántico completado.")

if __name__ == "__main__":
    main()