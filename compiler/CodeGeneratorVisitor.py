# Generated from Projekt.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ProjektParser import ProjektParser
else:
    from projekt.compiler.ProjektParser import ProjektParser

from .Utils import DType

# This class defines a complete generic visitor for a parse tree produced by ProjektParser.



class CodeGeneratorVisitor(ParseTreeVisitor):

    def __init__(self):
        super().__init__()
        self.symbols = dict()
        self.default_values = {
            DType.INT : "0",
            DType.FLOAT : "0.0",
            DType.BOOL : "false",
            DType.STRING : '""',
            DType.FILE : '""',
        }
        self.dtype_alias = {
            DType.INT : "I",
            DType.FLOAT : "F",
            DType.BOOL : "B",
            DType.STRING : "S",
            DType.FILE : "FILE",
        }
        self.label_counter = 0


    def convert_ints(self, left_type, left_code, right_type, right_code):
        result_type = DType.FLOAT if DType.FLOAT in [left_type, right_type] else DType.INT

        code = []
        code.extend(left_code)
        if result_type == DType.FLOAT and left_type == DType.INT:
            code.append("itof")

        code.extend(right_code)
        if result_type == DType.FLOAT and right_type == DType.INT:
            code.append("itof")

        return result_type, code

    # Visit a parse tree produced by ProjektParser#prog.
    def visitProg(self, ctx:ProjektParser.ProgContext):
        with open("output.txt", "w") as file:
            for stat in ctx.statement():
                _, code = self.visit(stat)
                for c in code:
                    file.write(f"{c}\n")
            

    # Visit a parse tree produced by ProjektParser#statement.
    def visitStatement(self, ctx:ProjektParser.StatementContext):
        if ctx.getChildCount() == 1 and ctx.getChild(0).getText() == ";":
            return None, []

        if ctx.expression() is not None:
            dtype, code = self.visit(ctx.expression())
            code.append("pop")
            return dtype, code

        return self.visit(ctx.getChild(0))


    # Visit a parse tree produced by ProjektParser#declaration.
    def visitDeclaration(self, ctx:ProjektParser.DeclarationContext):
        dtype = self.visit(ctx.primitive_type())

        code = []

        for identifier in ctx.IDENTIFIER():
            var = identifier.getText()
            self.symbols[var] = dtype
            code.append(f"push {self.dtype_alias[dtype]} {self.default_values[dtype]}")
            code.append(f"save {var}")
        return dtype, code

    # Visit a parse tree produced by ProjektParser#primitive_type.
    def visitPrimitive_type(self, ctx:ProjektParser.Primitive_typeContext):
        return DType(ctx.dtype.text)


    # Visit a parse tree produced by ProjektParser#mulDivMod.
    def visitMulDivMod(self, ctx:ProjektParser.MulDivModContext):
        left_type, left_code = self.visit(ctx.expression()[0])
        right_type, right_code = self.visit(ctx.expression()[1])
        if ctx.op.type == ctx.parser.MOD:
            code = []
            code.extend(left_code)
            code.extend(right_code)
            code.append("mod")
            return DType.INT, code

        result_type, code = self.convert_ints(left_type, left_code, right_type, right_code)

        code.append(f"{"div" if ctx.op.type == ctx.parser.DIV else "mul"} {self.dtype_alias[result_type]}")

        return result_type, code

    # Visit a parse tree produced by ProjektParser#parens.
    def visitParens(self, ctx:ProjektParser.ParensContext):
        dtype, code = self.visit(ctx.expression())
        return dtype, code


    # Visit a parse tree produced by ProjektParser#or.
    def visitOr(self, ctx:ProjektParser.OrContext):
        left_type, left_code = self.visit(ctx.expression()[0])
        right_type, right_code = self.visit(ctx.expression()[1])
        code = []
        code.extend(left_code)
        code.extend(right_code)
        code.append("or")
        return DType.BOOL, code


    # Visit a parse tree produced by ProjektParser#bool.
    def visitBool(self, ctx:ProjektParser.BoolContext):
        return DType.BOOL, [f"push B {ctx.BOOL().getText()}"]


    # Visit a parse tree produced by ProjektParser#string.
    def visitString(self, ctx:ProjektParser.StringContext):
        return DType.STRING, [f"push S {ctx.STRING().getText()}"]


    # Visit a parse tree produced by ProjektParser#addSubConcat.
    def visitAddSubConcat(self, ctx:ProjektParser.AddSubConcatContext):
        left_type, left_code = self.visit(ctx.expression()[0])
        right_type, right_code = self.visit(ctx.expression()[1])
        if ctx.op.type == ctx.parser.CONCAT:
            code = []
            code.extend(left_code)
            code.extend(right_code)
            code.append("concat")
            return DType.STRING, code

        result_type, code = self.convert_ints(left_type, left_code, right_type, right_code)

        code.append(f"{"add" if ctx.op.type == ctx.parser.ADD else "sub"} {self.dtype_alias[result_type]}")

        return result_type, code

    # Visit a parse tree produced by ProjektParser#assignment.
    def visitAssignment(self, ctx:ProjektParser.AssignmentContext):
        var = ctx.IDENTIFIER().getText()
        var_type = self.symbols[var]
        value_type, code = self.visit(ctx.expression())
        if var_type == DType.FLOAT and value_type == DType.INT:
            code.append("itof")
        code.append(f"save {var}")
        code.append(f"load {var}")
        return var_type, code
        
    # Visit a parse tree produced by ProjektParser#geLe.
    def visitGeLe(self, ctx:ProjektParser.GeLeContext):
        left_type, left_code = self.visit(ctx.expression()[0])
        right_type, right_code = self.visit(ctx.expression()[1])
        
        result_type, code = self.convert_ints(left_type, left_code, right_type, right_code)

        code.append(f"{"gt" if ctx.op.type == ctx.parser.GE else "lt"} {self.dtype_alias[result_type]}")
        return DType.BOOL, code


    # Visit a parse tree produced by ProjektParser#float.
    def visitFloat(self, ctx:ProjektParser.FloatContext):
        return DType.FLOAT, [f"push F {ctx.FLOAT().getText()}"]


    # Visit a parse tree produced by ProjektParser#eqNeq.
    def visitEqNeq(self, ctx:ProjektParser.EqNeqContext):
        left_type, left_code = self.visit(ctx.expression()[0])
        right_type, right_code = self.visit(ctx.expression()[1])
        
        if left_type == DType.STRING:
            result_type = DType.STRING
            code = []
            code.extend(left_code)
            code.extend(right_code)
        else:
            result_type, code = self.convert_ints(left_type, left_code, right_type, right_code)

        code.append(f"eq {self.dtype_alias[result_type]}")
        
        if ctx.op.type == ctx.parser.NEQ:
            code.append("not")

        return DType.BOOL, code


    # Visit a parse tree produced by ProjektParser#int.
    def visitInt(self, ctx:ProjektParser.IntContext):
        return DType.INT, [f"push I {ctx.INT().getText()}"]


    # Visit a parse tree produced by ProjektParser#not.
    def visitNot(self, ctx):
        dtype, code = self.visit(ctx.expression())
        code.append("not")
        return DType.BOOL, code


    # Visit a parse tree produced by ProjektParser#and.
    def visitAnd(self, ctx:ProjektParser.AndContext):
        left_type, left_code = self.visit(ctx.expression()[0])
        right_type, right_code = self.visit(ctx.expression()[1])
        code = []
        code.extend(left_code)
        code.extend(right_code)
        code.append("and")
        return DType.BOOL, code



    # Visit a parse tree produced by ProjektParser#unaryMinus.
    def visitUnaryMinus(self, ctx:ProjektParser.AndContext):
        code = []
        dtype, expression_code = self.visit(ctx.expression())
        code.extend(expression_code)
        code.append(f"uminus {self.dtype_alias[dtype]}")
        return dtype, code


    # Visit a parse tree produced by ProjektParser#id.
    def visitId(self, ctx:ProjektParser.IdContext):
        var = ctx.IDENTIFIER().getText()
        return self.symbols[var], [f"load {var}"]

    # Visit a parse tree produced by ProjektParser#read.
    def visitRead(self, ctx:ProjektParser.ReadContext):
        identifiers = ctx.IDENTIFIER()
        code = []

        for identifier in identifiers:
            dtype = self.symbols[identifier.getText()]
            code.append(f"read {self.dtype_alias[dtype]}")
            code.append(f"save {identifier.getText()}")
        return None, code


    # Visit a parse tree produced by ProjektParser#write.
    def visitWrite(self, ctx:ProjektParser.WriteContext):
        expressions = ctx.expression()
        code = []

        for expression in expressions:
            dtype, expr_code = self.visit(expression)
            code.extend(expr_code)

        code.append(f"print {len(expressions)}")
        return None, code

    # Visit a parse tree produced by ProjektParser#block.
    def visitBlock(self, ctx:ProjektParser.BlockContext):
        code = []
        for statement in ctx.statement():
            dtype, statement_code = self.visit(statement)
            code.extend(statement_code)
        return None, code

    # Visit a parse tree produced by ProjektParser#if.
    def visitIf(self, ctx:ProjektParser.IfContext):
        else_label = self.label_counter
        self.label_counter += 1
        end_label = self.label_counter
        self.label_counter += 1
        _, condition_code = self.visit(ctx.expression())
        _, body_code = self.visit(ctx.statement(0))

        code = []
        code.extend(condition_code)
        code.append(f"fjmp {else_label}")
        code.extend(body_code)

        code.append(f"jmp {end_label}")
        code.append(f"label {else_label}")
        if ctx.ELSE():
            _, else_code = self.visit(ctx.statement(1))
            code.extend(else_code)
        code.append(f"label {end_label}")

        return None, code


    # Visit a parse tree produced by ProjektParser#while.
    def visitWhile(self, ctx:ProjektParser.WhileContext):
        start_label = self.label_counter
        self.label_counter += 1
        end_label = self.label_counter
        self.label_counter += 1
        _, condition_code = self.visit(ctx.expression())
        _, body_code = self.visit(ctx.statement())

        code = [f"label {start_label}"]
        code.extend(condition_code)
        code.append(f"fjmp {end_label}")
        code.extend(body_code)
        code.append(f"jmp {start_label}")
        code.append(f"label {end_label}")
        return None, code

    # Visit a parse tree produced by ProjektParser#fopen.
    def visitFopen(self, ctx:ProjektParser.FopenContext):
        identifier = ctx.IDENTIFIER()
        code = []
        code.append(f"push S {ctx.STRING().getText()}")
        code.append(f"open")
        code.append(f"save {identifier.getText()}")
        return None, code

    # Visit a parse tree produced by ProjektParser#fwrite.
    def visitFwrite(self, ctx:ProjektParser.FwriteContext):
        expressions = ctx.expression()
        code = []

        for expression in expressions:
            dtype, expr_code = self.visit(expression)
            code.extend(expr_code)

        code.append(f"load {ctx.IDENTIFIER().getText()}")
        code.append(f"fwrite {len(expressions)}")
        return None, code



del ProjektParser