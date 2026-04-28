# Generated from Projekt.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ProjektParser import ProjektParser
else:
    from projekt.compiler.ProjektParser import ProjektParser

from .ErrorHandler import Errors
from .Utils import SymbolTable, DType

# This class defines a complete generic visitor for a parse tree produced by ProjektParser.

class TypeCheckerVisitor(ParseTreeVisitor):

    def __init__(self, errors : Errors):
        super().__init__()
        self.symbols = SymbolTable(errors)
        self.errors = errors

    # Visit a parse tree produced by ProjektParser#prog.
    def visitProg(self, ctx:ProjektParser.ProgContext):
        for stat in ctx.statement():
            self.visit(stat)


    # Visit a parse tree produced by ProjektParser#statement.
    def visitStatement(self, ctx:ProjektParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjektParser#declaration.
    def visitDeclaration(self, ctx:ProjektParser.DeclarationContext):
        dtype = self.visit(ctx.primitive_type())
        for identifier in ctx.IDENTIFIER():
            self.symbols[identifier.getSymbol()] = dtype
        return dtype

    # Visit a parse tree produced by ProjektParser#primitive_type.
    def visitPrimitive_type(self, ctx:ProjektParser.Primitive_typeContext):
        return DType(ctx.dtype.text)


    # Visit a parse tree produced by ProjektParser#mulDivMod.
    def visitMulDivMod(self, ctx:ProjektParser.MulDivModContext):
        left = self.visit(ctx.expression()[0])
        right = self.visit(ctx.expression()[1])

        if left == DType.ERROR or right == DType.ERROR:
            return DType.ERROR

        if left not in [DType.INT, DType.FLOAT] or right not in [DType.INT, DType.FLOAT]:
            msg = "floats or integers"
            if ctx.op.type == ctx.parser.MOD:
                msg = "integers"
            self.errors.add(ctx.op, f"'{ctx.op.text}' can only be used with floats or {msg}.")
            return DType.ERROR
        
        if ctx.op.type == ctx.parser.MOD:
            if left == DType.FLOAT or right == DType.FLOAT:
                self.errors.add(ctx.op, "'%' can only be used with integers.")
                return DType.ERROR
            return DType.INT

        if left == DType.FLOAT or right == DType.FLOAT:
            return DType.FLOAT
        return DType.INT

    # Visit a parse tree produced by ProjektParser#parens.
    def visitParens(self, ctx:ProjektParser.ParensContext):
        return self.visit(ctx.expression())


    # Visit a parse tree produced by ProjektParser#or.
    def visitOr(self, ctx:ProjektParser.OrContext):
        left = self.visit(ctx.expression()[0])
        right = self.visit(ctx.expression()[1])

        if left == DType.ERROR or right == DType.ERROR:
            return DType.ERROR
        
        if left != DType.BOOL or right != DType.BOOL:
            self.errors.add(ctx.op, f"'{ctx.op.text}' can only be used with booleans.")
            return DType.ERROR
        
        return DType.BOOL


    # Visit a parse tree produced by ProjektParser#bool.
    def visitBool(self, ctx:ProjektParser.BoolContext):
        return DType.BOOL


    # Visit a parse tree produced by ProjektParser#string.
    def visitString(self, ctx:ProjektParser.StringContext):
        return DType.STRING


    # Visit a parse tree produced by ProjektParser#addSubConcat.
    def visitAddSubConcat(self, ctx:ProjektParser.AddSubConcatContext):
        left = self.visit(ctx.expression()[0])
        right = self.visit(ctx.expression()[1])

        if left == DType.ERROR or right == DType.ERROR:
            return DType.ERROR

        if ctx.op.type == ctx.parser.CONCAT:
            if left == DType.STRING and right == DType.STRING:
                return DType.STRING
            else:
                self.errors.add(ctx.op, f"'.' can only be used with strings.")
                return DType.ERROR

        if left not in [DType.INT, DType.FLOAT] or right not in [DType.INT, DType.FLOAT]:
            self.errors.add(ctx.op, f"'{ctx.op.text}' can only be used with floats or integers.")  
            return DType.ERROR
    
        if left == DType.FLOAT or right == DType.FLOAT:
            return DType.FLOAT
        return DType.INT


    # Visit a parse tree produced by ProjektParser#assignment.
    def visitAssignment(self, ctx:ProjektParser.AssignmentContext):
        var = self.symbols[ctx.IDENTIFIER().getSymbol()]
        value = self.visit(ctx.expression())

        if value == DType.ERROR or var == DType.ERROR:
            return DType.ERROR

        if var == value:
            return var

        if var == DType.FLOAT and value == DType.INT:
            return DType.FLOAT

        self.errors.add(ctx.op, f"assigning {value} to {var} variable.")
        return DType.ERROR

    # Visit a parse tree produced by ProjektParser#geLe.
    def visitGeLe(self, ctx:ProjektParser.GeLeContext):
        left = self.visit(ctx.expression()[0])
        right = self.visit(ctx.expression()[1])

        if left == DType.ERROR or right == DType.ERROR:
            return DType.ERROR

        if left not in [DType.INT, DType.FLOAT] or right not in [DType.INT, DType.FLOAT]:
            self.errors.add(ctx.op, f"'{ctx.op.text}' can only be used with floats or integers.")  
            return DType.ERROR
        return DType.BOOL


    # Visit a parse tree produced by ProjektParser#float.
    def visitFloat(self, ctx:ProjektParser.FloatContext):
        return DType.FLOAT


    # Visit a parse tree produced by ProjektParser#eqNeq.
    def visitEqNeq(self, ctx:ProjektParser.EqNeqContext):
        left = self.visit(ctx.expression()[0])
        right = self.visit(ctx.expression()[1])

        if left == DType.ERROR or right == DType.ERROR:
            return DType.ERROR

        if left == DType.STRING or right == DType.STRING:
            if left == DType.STRING and right == DType.STRING:
                return DType.BOOL
            self.errors.add(ctx.op, f"'{ctx.op.text}' can not compare string with numeral.")
            return DType.ERROR

        if left not in [DType.INT, DType.FLOAT] or right not in [DType.INT, DType.FLOAT]:
            self.errors.add(ctx.op, f"'{ctx.op.text}' can only be used with floats, integers or strings.")  
            return DType.ERROR
        return DType.BOOL


    # Visit a parse tree produced by ProjektParser#int.
    def visitInt(self, ctx:ProjektParser.IntContext):
        return DType.INT


    # Visit a parse tree produced by ProjektParser#not.
    def visitNot(self, ctx):
        right = self.visit(ctx.expression())

        if right == DType.ERROR:
            return DType.ERROR

        if right != DType.BOOL:
            self.errors.add(ctx.op, "'!' can only be used with booleans.")
            return DType.ERROR
        return DType.BOOL


    # Visit a parse tree produced by ProjektParser#and.
    def visitAnd(self, ctx:ProjektParser.AndContext):
        left = self.visit(ctx.expression()[0])
        right = self.visit(ctx.expression()[1])

        if left == DType.ERROR or right == DType.ERROR:
            return DType.ERROR
        
        if left != DType.BOOL or right != DType.BOOL:
            self.errors.add(ctx.op, f"'{ctx.op.text}' can only be used with booleans.")
            return DType.ERROR
        
        return DType.BOOL



    # Visit a parse tree produced by ProjektParser#unaryMinus.
    def visitUnaryMinus(self, ctx):
        right = self.visit(ctx.expression())

        if right == DType.ERROR:
            return DType.ERROR

        if right not in [DType.INT, DType.FLOAT]:
            self.errors.add(ctx.op, "'-' can only be used with integers or floats.")
            return DType.ERROR

        return right


    # Visit a parse tree produced by ProjektParser#id.
    def visitId(self, ctx:ProjektParser.IdContext):
        return self.symbols[ctx.IDENTIFIER().getSymbol()]


    # Visit a parse tree produced by ProjektParser#read.
    def visitRead(self, ctx:ProjektParser.ReadContext):
        for identifier in ctx.IDENTIFIER():
            self.symbols[identifier.getSymbol()]
        return None


    # Visit a parse tree produced by ProjektParser#write.
    def visitWrite(self, ctx:ProjektParser.WriteContext):
        for expr in ctx.expression():
            self.visit(expr)
        return None


    # Visit a parse tree produced by ProjektParser#block.
    def visitBlock(self, ctx:ProjektParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjektParser#if.
    def visitIf(self, ctx:ProjektParser.IfContext):
        condition = self.visit(ctx.expression())

        if condition != DType.ERROR and condition != DType.BOOL:
            self.errors.add(ctx.IF().getSymbol(), "if condition must be boolean.")
            return DType.ERROR

        self.visit(ctx.statement(0))

        if ctx.ELSE():
            self.visit(ctx.statement(1))

        return None



    # Visit a parse tree produced by ProjektParser#while.
    def visitWhile(self, ctx:ProjektParser.WhileContext):
        condition = self.visit(ctx.expression())

        if condition != DType.ERROR and condition != DType.BOOL:
            self.errors.add(ctx.WHILE().getSymbol(), "while condition must be boolean.")
            return DType.ERROR
        
        self.visit(ctx.statement())

        return None

    # Visit a parse tree produced by ProjektParser#fopen.
    def visitFopen(self, ctx:ProjektParser.FopenContext):
        var = self.symbols[ctx.IDENTIFIER().getSymbol()]

        if var != DType.FILE:
            self.errors.add(ctx.IDENTIFIER().getSymbol(), f"'{ctx.IDENTIFIER().getText()}' must be file type.")
            return DType.ERROR

        return None

    # Visit a parse tree produced by ProjektParser#fwrite.
    def visitFwrite(self, ctx:ProjektParser.FwriteContext):
        var = self.symbols[ctx.IDENTIFIER().getSymbol()]

        if var != DType.FILE:
            self.errors.add(ctx.IDENTIFIER().getSymbol(), f"'{ctx.IDENTIFIER().getText()}' must be file type.")
            return DType.ERROR

        for expression in ctx.expression():
            self.visit(expression)

        return None



del ProjektParser