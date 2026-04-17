from generated.WhileLangVisitor import WhileLangVisitor
from .SymbolTable import SymbolTable, Symbol

class SemanticVisitor(WhileLangVisitor):
    def __init__(self):
        self.table = SymbolTable()

    # 🔹 DECLARACIÓN
    def visitDeclaration(self, ctx):
        name = ctx.ID().getText()
        type_ = ctx.varType().getText()

        if not self.table.insert(name, Symbol(name, type_)):
            return None

        if ctx.expr():
            expr_type = self.visit(ctx.expr())
            if expr_type != type_ and expr_type != 'error':
                print("Error semántico: tipos incompatibles")

        return None

    # 🔹 ASIGNACIÓN
    def visitAssignment(self, ctx):
        name = ctx.ID().getText()
        symbol = self.table.lookup(name)

        if not symbol:
            print(f"Error semántico: '{name}' no declarada")
            return None

        expr_type = self.visit(ctx.expr())

        if expr_type != symbol.type and expr_type != 'error':
            print("Error semántico: asignación incorrecta")

        return None

    # 🔹 IDENTIFICADOR
    def visitIdExpr(self, ctx):
        name = ctx.ID().getText()
        symbol = self.table.lookup(name)

        if not symbol:
            print(f"Error semántico: '{name}' no declarada")
            return 'error'

        return symbol.type

    # 🔹 NÚMERO
    def visitNumberExpr(self, ctx):
        return 'int'

    # 🔹 STRING
    def visitStringExpr(self, ctx):
        return 'string'

    # 🔥 ARITMÉTICA (CORRECTA Y SEGURA)
    def visitArithmeticExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()

        # int con int → OK
        if left == 'int' and right == 'int':
            return 'int'

        # string + string → OK
        if op == '+' and left == 'string' and right == 'string':
            return 'string'

        print("Error semántico: operación inválida")
        return 'error'

    # 🔹 COMPARACIÓN
    def visitComparisonExpr(self, ctx):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        if left != right:
            print("Error semántico: tipos incompatibles")
            return 'error'

        # SOLO ENTEROS
        if left != 'int':
            print("Error semántico: solo enteros en comparación")
            return 'error'

        return 'int'

    # 🔥 VALIDACIÓN DE CONDICIÓN (CASO 5)
    def visitCondition(self, ctx):
        # if (s)
        if ctx.getChildCount() == 1:
            expr_type = self.visit(ctx.expr(0))

            if expr_type != 'int':
                print("Error semántico: condición inválida")

            return expr_type

        # if (a < b)
        else:
            return self.visitChildren(ctx)

    # 🔹 IF CON SCOPES CORRECTOS
    def visitIfStatement(self, ctx):
        self.visit(ctx.condition())

        statements = ctx.statement()

        # THEN
        self.table.enter_scope()
        half = len(statements) // (2 if ctx.ELSE() else 1)
        for stmt in statements[:half]:
            self.visit(stmt)
        self.table.exit_scope()

        # ELSE
        if ctx.ELSE():
            self.table.enter_scope()
            for stmt in statements[half:]:
                self.visit(stmt)
            self.table.exit_scope()

        return None

    # 🔹 WHILE
    def visitWhileStatement(self, ctx):
        self.visit(ctx.condition())

        self.table.enter_scope()
        for stmt in ctx.statement():
            self.visit(stmt)
        self.table.exit_scope()

        return None