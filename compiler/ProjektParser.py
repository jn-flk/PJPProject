# Generated from Projekt.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,36,142,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,1,0,4,0,22,8,0,11,0,12,0,23,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,1,42,8,1,
        1,2,1,2,1,2,1,2,5,2,48,8,2,10,2,12,2,51,9,2,1,3,1,3,1,3,1,3,3,3,
        57,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,
        4,1,4,1,4,3,4,76,8,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,
        1,4,1,4,1,4,1,4,1,4,1,4,1,4,5,4,96,8,4,10,4,12,4,99,9,4,1,5,1,5,
        1,5,1,5,5,5,105,8,5,10,5,12,5,108,9,5,1,6,1,6,1,6,1,6,5,6,114,8,
        6,10,6,12,6,117,9,6,1,7,1,7,4,7,121,8,7,11,7,12,7,122,1,7,1,7,1,
        8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,134,8,8,1,9,1,9,1,9,1,9,1,9,1,9,1,
        9,0,1,8,10,0,2,4,6,8,10,12,14,16,18,0,4,2,0,21,22,25,25,2,0,23,24,
        26,26,1,0,27,28,1,0,30,31,161,0,21,1,0,0,0,2,41,1,0,0,0,4,43,1,0,
        0,0,6,56,1,0,0,0,8,75,1,0,0,0,10,100,1,0,0,0,12,109,1,0,0,0,14,118,
        1,0,0,0,16,126,1,0,0,0,18,135,1,0,0,0,20,22,3,2,1,0,21,20,1,0,0,
        0,22,23,1,0,0,0,23,21,1,0,0,0,23,24,1,0,0,0,24,1,1,0,0,0,25,42,5,
        1,0,0,26,27,3,4,2,0,27,28,5,1,0,0,28,42,1,0,0,0,29,30,3,8,4,0,30,
        31,5,1,0,0,31,42,1,0,0,0,32,33,3,10,5,0,33,34,5,1,0,0,34,42,1,0,
        0,0,35,36,3,12,6,0,36,37,5,1,0,0,37,42,1,0,0,0,38,42,3,14,7,0,39,
        42,3,16,8,0,40,42,3,18,9,0,41,25,1,0,0,0,41,26,1,0,0,0,41,29,1,0,
        0,0,41,32,1,0,0,0,41,35,1,0,0,0,41,38,1,0,0,0,41,39,1,0,0,0,41,40,
        1,0,0,0,42,3,1,0,0,0,43,44,3,6,3,0,44,49,5,20,0,0,45,46,5,2,0,0,
        46,48,5,20,0,0,47,45,1,0,0,0,48,51,1,0,0,0,49,47,1,0,0,0,49,50,1,
        0,0,0,50,5,1,0,0,0,51,49,1,0,0,0,52,57,5,7,0,0,53,57,5,8,0,0,54,
        57,5,9,0,0,55,57,5,10,0,0,56,52,1,0,0,0,56,53,1,0,0,0,56,54,1,0,
        0,0,56,55,1,0,0,0,57,7,1,0,0,0,58,59,6,4,-1,0,59,60,5,20,0,0,60,
        61,5,29,0,0,61,76,3,8,4,9,62,63,5,34,0,0,63,76,3,8,4,8,64,65,5,24,
        0,0,65,76,3,8,4,7,66,67,5,3,0,0,67,68,3,8,4,0,68,69,5,4,0,0,69,76,
        1,0,0,0,70,76,5,11,0,0,71,76,5,20,0,0,72,76,5,12,0,0,73,76,5,13,
        0,0,74,76,5,14,0,0,75,58,1,0,0,0,75,62,1,0,0,0,75,64,1,0,0,0,75,
        66,1,0,0,0,75,70,1,0,0,0,75,71,1,0,0,0,75,72,1,0,0,0,75,73,1,0,0,
        0,75,74,1,0,0,0,76,97,1,0,0,0,77,78,10,15,0,0,78,79,7,0,0,0,79,96,
        3,8,4,16,80,81,10,14,0,0,81,82,7,1,0,0,82,96,3,8,4,15,83,84,10,13,
        0,0,84,85,7,2,0,0,85,96,3,8,4,14,86,87,10,12,0,0,87,88,7,3,0,0,88,
        96,3,8,4,13,89,90,10,11,0,0,90,91,5,32,0,0,91,96,3,8,4,12,92,93,
        10,10,0,0,93,94,5,33,0,0,94,96,3,8,4,11,95,77,1,0,0,0,95,80,1,0,
        0,0,95,83,1,0,0,0,95,86,1,0,0,0,95,89,1,0,0,0,95,92,1,0,0,0,96,99,
        1,0,0,0,97,95,1,0,0,0,97,98,1,0,0,0,98,9,1,0,0,0,99,97,1,0,0,0,100,
        101,5,18,0,0,101,106,5,20,0,0,102,103,5,2,0,0,103,105,5,20,0,0,104,
        102,1,0,0,0,105,108,1,0,0,0,106,104,1,0,0,0,106,107,1,0,0,0,107,
        11,1,0,0,0,108,106,1,0,0,0,109,110,5,19,0,0,110,115,3,8,4,0,111,
        112,5,2,0,0,112,114,3,8,4,0,113,111,1,0,0,0,114,117,1,0,0,0,115,
        113,1,0,0,0,115,116,1,0,0,0,116,13,1,0,0,0,117,115,1,0,0,0,118,120,
        5,5,0,0,119,121,3,2,1,0,120,119,1,0,0,0,121,122,1,0,0,0,122,120,
        1,0,0,0,122,123,1,0,0,0,123,124,1,0,0,0,124,125,5,6,0,0,125,15,1,
        0,0,0,126,127,5,16,0,0,127,128,5,3,0,0,128,129,3,8,4,0,129,130,5,
        4,0,0,130,133,3,2,1,0,131,132,5,17,0,0,132,134,3,2,1,0,133,131,1,
        0,0,0,133,134,1,0,0,0,134,17,1,0,0,0,135,136,5,15,0,0,136,137,5,
        3,0,0,137,138,3,8,4,0,138,139,5,4,0,0,139,140,3,2,1,0,140,19,1,0,
        0,0,11,23,41,49,56,75,95,97,106,115,122,133
    ]

class ProjektParser ( Parser ):

    grammarFileName = "Projekt.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "';'", "','", "'('", "')'", "'{'", "'}'", 
                     "'int'", "'float'", "'bool'", "'string'", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'while'", "'if'", 
                     "'else'", "'read'", "'write'", "<INVALID>", "'*'", 
                     "'/'", "'+'", "'-'", "'%'", "'.'", "'<'", "'>'", "'='", 
                     "'=='", "'!='", "'&&'", "'||'", "'!'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "INT_TYPE", 
                      "FLOAT_TYPE", "BOOL_TYPE", "STRING_TYPE", "INT", "FLOAT", 
                      "BOOL", "STRING", "WHILE", "IF", "ELSE", "READ", "WRITE", 
                      "IDENTIFIER", "MUL", "DIV", "ADD", "SUB", "MOD", "CONCAT", 
                      "LE", "GE", "ASS", "EQ", "NEQ", "AND", "OR", "NOT", 
                      "COMMENT", "WS" ]

    RULE_prog = 0
    RULE_statement = 1
    RULE_declaration = 2
    RULE_primitive_type = 3
    RULE_expression = 4
    RULE_read = 5
    RULE_write = 6
    RULE_block = 7
    RULE_if = 8
    RULE_while = 9

    ruleNames =  [ "prog", "statement", "declaration", "primitive_type", 
                   "expression", "read", "write", "block", "if", "while" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    INT_TYPE=7
    FLOAT_TYPE=8
    BOOL_TYPE=9
    STRING_TYPE=10
    INT=11
    FLOAT=12
    BOOL=13
    STRING=14
    WHILE=15
    IF=16
    ELSE=17
    READ=18
    WRITE=19
    IDENTIFIER=20
    MUL=21
    DIV=22
    ADD=23
    SUB=24
    MOD=25
    CONCAT=26
    LE=27
    GE=28
    ASS=29
    EQ=30
    NEQ=31
    AND=32
    OR=33
    NOT=34
    COMMENT=35
    WS=36

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.StatementContext)
            else:
                return self.getTypedRuleContext(ProjektParser.StatementContext,i)


        def getRuleIndex(self):
            return ProjektParser.RULE_prog

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProg" ):
                listener.enterProg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProg" ):
                listener.exitProg(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProg" ):
                return visitor.visitProg(self)
            else:
                return visitor.visitChildren(self)




    def prog(self):

        localctx = ProjektParser.ProgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_prog)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 21 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 20
                self.statement()
                self.state = 23 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 17198612394) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declaration(self):
            return self.getTypedRuleContext(ProjektParser.DeclarationContext,0)


        def expression(self):
            return self.getTypedRuleContext(ProjektParser.ExpressionContext,0)


        def read(self):
            return self.getTypedRuleContext(ProjektParser.ReadContext,0)


        def write(self):
            return self.getTypedRuleContext(ProjektParser.WriteContext,0)


        def block(self):
            return self.getTypedRuleContext(ProjektParser.BlockContext,0)


        def if_(self):
            return self.getTypedRuleContext(ProjektParser.IfContext,0)


        def while_(self):
            return self.getTypedRuleContext(ProjektParser.WhileContext,0)


        def getRuleIndex(self):
            return ProjektParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = ProjektParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 41
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 25
                self.match(ProjektParser.T__0)
                pass
            elif token in [7, 8, 9, 10]:
                self.enterOuterAlt(localctx, 2)
                self.state = 26
                self.declaration()
                self.state = 27
                self.match(ProjektParser.T__0)
                pass
            elif token in [3, 11, 12, 13, 14, 20, 24, 34]:
                self.enterOuterAlt(localctx, 3)
                self.state = 29
                self.expression(0)
                self.state = 30
                self.match(ProjektParser.T__0)
                pass
            elif token in [18]:
                self.enterOuterAlt(localctx, 4)
                self.state = 32
                self.read()
                self.state = 33
                self.match(ProjektParser.T__0)
                pass
            elif token in [19]:
                self.enterOuterAlt(localctx, 5)
                self.state = 35
                self.write()
                self.state = 36
                self.match(ProjektParser.T__0)
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 6)
                self.state = 38
                self.block()
                pass
            elif token in [16]:
                self.enterOuterAlt(localctx, 7)
                self.state = 39
                self.if_()
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 8)
                self.state = 40
                self.while_()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclarationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primitive_type(self):
            return self.getTypedRuleContext(ProjektParser.Primitive_typeContext,0)


        def IDENTIFIER(self, i:int=None):
            if i is None:
                return self.getTokens(ProjektParser.IDENTIFIER)
            else:
                return self.getToken(ProjektParser.IDENTIFIER, i)

        def getRuleIndex(self):
            return ProjektParser.RULE_declaration

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeclaration" ):
                listener.enterDeclaration(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeclaration" ):
                listener.exitDeclaration(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaration" ):
                return visitor.visitDeclaration(self)
            else:
                return visitor.visitChildren(self)




    def declaration(self):

        localctx = ProjektParser.DeclarationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_declaration)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 43
            self.primitive_type()
            self.state = 44
            self.match(ProjektParser.IDENTIFIER)
            self.state = 49
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 45
                self.match(ProjektParser.T__1)
                self.state = 46
                self.match(ProjektParser.IDENTIFIER)
                self.state = 51
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Primitive_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.dtype = None # Token

        def INT_TYPE(self):
            return self.getToken(ProjektParser.INT_TYPE, 0)

        def FLOAT_TYPE(self):
            return self.getToken(ProjektParser.FLOAT_TYPE, 0)

        def BOOL_TYPE(self):
            return self.getToken(ProjektParser.BOOL_TYPE, 0)

        def STRING_TYPE(self):
            return self.getToken(ProjektParser.STRING_TYPE, 0)

        def getRuleIndex(self):
            return ProjektParser.RULE_primitive_type

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrimitive_type" ):
                listener.enterPrimitive_type(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrimitive_type" ):
                listener.exitPrimitive_type(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimitive_type" ):
                return visitor.visitPrimitive_type(self)
            else:
                return visitor.visitChildren(self)




    def primitive_type(self):

        localctx = ProjektParser.Primitive_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_primitive_type)
        try:
            self.state = 56
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                self.enterOuterAlt(localctx, 1)
                self.state = 52
                localctx.dtype = self.match(ProjektParser.INT_TYPE)
                pass
            elif token in [8]:
                self.enterOuterAlt(localctx, 2)
                self.state = 53
                localctx.dtype = self.match(ProjektParser.FLOAT_TYPE)
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 3)
                self.state = 54
                localctx.dtype = self.match(ProjektParser.BOOL_TYPE)
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 4)
                self.state = 55
                localctx.dtype = self.match(ProjektParser.STRING_TYPE)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return ProjektParser.RULE_expression

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class MulDivModContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)

        def MUL(self):
            return self.getToken(ProjektParser.MUL, 0)
        def DIV(self):
            return self.getToken(ProjektParser.DIV, 0)
        def MOD(self):
            return self.getToken(ProjektParser.MOD, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMulDivMod" ):
                listener.enterMulDivMod(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMulDivMod" ):
                listener.exitMulDivMod(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDivMod" ):
                return visitor.visitMulDivMod(self)
            else:
                return visitor.visitChildren(self)


    class ParensContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expression(self):
            return self.getTypedRuleContext(ProjektParser.ExpressionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParens" ):
                listener.enterParens(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParens" ):
                listener.exitParens(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParens" ):
                return visitor.visitParens(self)
            else:
                return visitor.visitChildren(self)


    class OrContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)

        def OR(self):
            return self.getToken(ProjektParser.OR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOr" ):
                listener.enterOr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOr" ):
                listener.exitOr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOr" ):
                return visitor.visitOr(self)
            else:
                return visitor.visitChildren(self)


    class BoolContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def BOOL(self):
            return self.getToken(ProjektParser.BOOL, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBool" ):
                listener.enterBool(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBool" ):
                listener.exitBool(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBool" ):
                return visitor.visitBool(self)
            else:
                return visitor.visitChildren(self)


    class StringContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(ProjektParser.STRING, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterString" ):
                listener.enterString(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitString" ):
                listener.exitString(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitString" ):
                return visitor.visitString(self)
            else:
                return visitor.visitChildren(self)


    class AddSubConcatContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)

        def ADD(self):
            return self.getToken(ProjektParser.ADD, 0)
        def SUB(self):
            return self.getToken(ProjektParser.SUB, 0)
        def CONCAT(self):
            return self.getToken(ProjektParser.CONCAT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddSubConcat" ):
                listener.enterAddSubConcat(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddSubConcat" ):
                listener.exitAddSubConcat(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddSubConcat" ):
                return visitor.visitAddSubConcat(self)
            else:
                return visitor.visitChildren(self)


    class AssignmentContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def IDENTIFIER(self):
            return self.getToken(ProjektParser.IDENTIFIER, 0)
        def expression(self):
            return self.getTypedRuleContext(ProjektParser.ExpressionContext,0)

        def ASS(self):
            return self.getToken(ProjektParser.ASS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssignment" ):
                listener.enterAssignment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssignment" ):
                listener.exitAssignment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignment" ):
                return visitor.visitAssignment(self)
            else:
                return visitor.visitChildren(self)


    class GeLeContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)

        def LE(self):
            return self.getToken(ProjektParser.LE, 0)
        def GE(self):
            return self.getToken(ProjektParser.GE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGeLe" ):
                listener.enterGeLe(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGeLe" ):
                listener.exitGeLe(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGeLe" ):
                return visitor.visitGeLe(self)
            else:
                return visitor.visitChildren(self)


    class FloatContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FLOAT(self):
            return self.getToken(ProjektParser.FLOAT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFloat" ):
                listener.enterFloat(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFloat" ):
                listener.exitFloat(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFloat" ):
                return visitor.visitFloat(self)
            else:
                return visitor.visitChildren(self)


    class EqNeqContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)

        def EQ(self):
            return self.getToken(ProjektParser.EQ, 0)
        def NEQ(self):
            return self.getToken(ProjektParser.NEQ, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEqNeq" ):
                listener.enterEqNeq(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEqNeq" ):
                listener.exitEqNeq(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEqNeq" ):
                return visitor.visitEqNeq(self)
            else:
                return visitor.visitChildren(self)


    class IntContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INT(self):
            return self.getToken(ProjektParser.INT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInt" ):
                listener.enterInt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInt" ):
                listener.exitInt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInt" ):
                return visitor.visitInt(self)
            else:
                return visitor.visitChildren(self)


    class NotContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self):
            return self.getTypedRuleContext(ProjektParser.ExpressionContext,0)

        def NOT(self):
            return self.getToken(ProjektParser.NOT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNot" ):
                listener.enterNot(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNot" ):
                listener.exitNot(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNot" ):
                return visitor.visitNot(self)
            else:
                return visitor.visitChildren(self)


    class AndContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)

        def AND(self):
            return self.getToken(ProjektParser.AND, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAnd" ):
                listener.enterAnd(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAnd" ):
                listener.exitAnd(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAnd" ):
                return visitor.visitAnd(self)
            else:
                return visitor.visitChildren(self)


    class UnaryMinusContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self):
            return self.getTypedRuleContext(ProjektParser.ExpressionContext,0)

        def SUB(self):
            return self.getToken(ProjektParser.SUB, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnaryMinus" ):
                listener.enterUnaryMinus(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnaryMinus" ):
                listener.exitUnaryMinus(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryMinus" ):
                return visitor.visitUnaryMinus(self)
            else:
                return visitor.visitChildren(self)


    class IdContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a ProjektParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENTIFIER(self):
            return self.getToken(ProjektParser.IDENTIFIER, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterId" ):
                listener.enterId(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitId" ):
                listener.exitId(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitId" ):
                return visitor.visitId(self)
            else:
                return visitor.visitChildren(self)



    def expression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = ProjektParser.ExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 8
        self.enterRecursionRule(localctx, 8, self.RULE_expression, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 75
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                localctx = ProjektParser.AssignmentContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 59
                self.match(ProjektParser.IDENTIFIER)
                self.state = 60
                localctx.op = self.match(ProjektParser.ASS)
                self.state = 61
                self.expression(9)
                pass

            elif la_ == 2:
                localctx = ProjektParser.NotContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 62
                localctx.op = self.match(ProjektParser.NOT)
                self.state = 63
                self.expression(8)
                pass

            elif la_ == 3:
                localctx = ProjektParser.UnaryMinusContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 64
                localctx.op = self.match(ProjektParser.SUB)
                self.state = 65
                self.expression(7)
                pass

            elif la_ == 4:
                localctx = ProjektParser.ParensContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 66
                self.match(ProjektParser.T__2)
                self.state = 67
                self.expression(0)
                self.state = 68
                self.match(ProjektParser.T__3)
                pass

            elif la_ == 5:
                localctx = ProjektParser.IntContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 70
                self.match(ProjektParser.INT)
                pass

            elif la_ == 6:
                localctx = ProjektParser.IdContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 71
                self.match(ProjektParser.IDENTIFIER)
                pass

            elif la_ == 7:
                localctx = ProjektParser.FloatContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 72
                self.match(ProjektParser.FLOAT)
                pass

            elif la_ == 8:
                localctx = ProjektParser.BoolContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 73
                self.match(ProjektParser.BOOL)
                pass

            elif la_ == 9:
                localctx = ProjektParser.StringContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 74
                self.match(ProjektParser.STRING)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 97
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 95
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
                    if la_ == 1:
                        localctx = ProjektParser.MulDivModContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 77
                        if not self.precpred(self._ctx, 15):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 15)")
                        self.state = 78
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 39845888) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 79
                        self.expression(16)
                        pass

                    elif la_ == 2:
                        localctx = ProjektParser.AddSubConcatContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 80
                        if not self.precpred(self._ctx, 14):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 14)")
                        self.state = 81
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 92274688) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 82
                        self.expression(15)
                        pass

                    elif la_ == 3:
                        localctx = ProjektParser.GeLeContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 83
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 84
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==27 or _la==28):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 85
                        self.expression(14)
                        pass

                    elif la_ == 4:
                        localctx = ProjektParser.EqNeqContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 86
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 87
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==30 or _la==31):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 88
                        self.expression(13)
                        pass

                    elif la_ == 5:
                        localctx = ProjektParser.AndContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 89
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 90
                        localctx.op = self.match(ProjektParser.AND)
                        self.state = 91
                        self.expression(12)
                        pass

                    elif la_ == 6:
                        localctx = ProjektParser.OrContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 92
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 93
                        localctx.op = self.match(ProjektParser.OR)
                        self.state = 94
                        self.expression(11)
                        pass

             
                self.state = 99
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ReadContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def READ(self):
            return self.getToken(ProjektParser.READ, 0)

        def IDENTIFIER(self, i:int=None):
            if i is None:
                return self.getTokens(ProjektParser.IDENTIFIER)
            else:
                return self.getToken(ProjektParser.IDENTIFIER, i)

        def getRuleIndex(self):
            return ProjektParser.RULE_read

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRead" ):
                listener.enterRead(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRead" ):
                listener.exitRead(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRead" ):
                return visitor.visitRead(self)
            else:
                return visitor.visitChildren(self)




    def read(self):

        localctx = ProjektParser.ReadContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_read)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 100
            self.match(ProjektParser.READ)
            self.state = 101
            self.match(ProjektParser.IDENTIFIER)
            self.state = 106
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 102
                self.match(ProjektParser.T__1)
                self.state = 103
                self.match(ProjektParser.IDENTIFIER)
                self.state = 108
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WriteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WRITE(self):
            return self.getToken(ProjektParser.WRITE, 0)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)


        def getRuleIndex(self):
            return ProjektParser.RULE_write

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWrite" ):
                listener.enterWrite(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWrite" ):
                listener.exitWrite(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWrite" ):
                return visitor.visitWrite(self)
            else:
                return visitor.visitChildren(self)




    def write(self):

        localctx = ProjektParser.WriteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_write)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 109
            self.match(ProjektParser.WRITE)
            self.state = 110
            self.expression(0)
            self.state = 115
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 111
                self.match(ProjektParser.T__1)
                self.state = 112
                self.expression(0)
                self.state = 117
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.StatementContext)
            else:
                return self.getTypedRuleContext(ProjektParser.StatementContext,i)


        def getRuleIndex(self):
            return ProjektParser.RULE_block

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlock" ):
                listener.enterBlock(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlock" ):
                listener.exitBlock(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = ProjektParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 118
            self.match(ProjektParser.T__4)
            self.state = 120 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 119
                self.statement()
                self.state = 122 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 17198612394) != 0)):
                    break

            self.state = 124
            self.match(ProjektParser.T__5)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(ProjektParser.IF, 0)

        def expression(self):
            return self.getTypedRuleContext(ProjektParser.ExpressionContext,0)


        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.StatementContext)
            else:
                return self.getTypedRuleContext(ProjektParser.StatementContext,i)


        def ELSE(self):
            return self.getToken(ProjektParser.ELSE, 0)

        def getRuleIndex(self):
            return ProjektParser.RULE_if

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIf" ):
                listener.enterIf(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIf" ):
                listener.exitIf(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIf" ):
                return visitor.visitIf(self)
            else:
                return visitor.visitChildren(self)




    def if_(self):

        localctx = ProjektParser.IfContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_if)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 126
            self.match(ProjektParser.IF)
            self.state = 127
            self.match(ProjektParser.T__2)
            self.state = 128
            self.expression(0)
            self.state = 129
            self.match(ProjektParser.T__3)
            self.state = 130
            self.statement()
            self.state = 133
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
            if la_ == 1:
                self.state = 131
                self.match(ProjektParser.ELSE)
                self.state = 132
                self.statement()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhileContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHILE(self):
            return self.getToken(ProjektParser.WHILE, 0)

        def expression(self):
            return self.getTypedRuleContext(ProjektParser.ExpressionContext,0)


        def statement(self):
            return self.getTypedRuleContext(ProjektParser.StatementContext,0)


        def getRuleIndex(self):
            return ProjektParser.RULE_while

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhile" ):
                listener.enterWhile(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhile" ):
                listener.exitWhile(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhile" ):
                return visitor.visitWhile(self)
            else:
                return visitor.visitChildren(self)




    def while_(self):

        localctx = ProjektParser.WhileContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_while)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 135
            self.match(ProjektParser.WHILE)
            self.state = 136
            self.match(ProjektParser.T__2)
            self.state = 137
            self.expression(0)
            self.state = 138
            self.match(ProjektParser.T__3)
            self.state = 139
            self.statement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[4] = self.expression_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expression_sempred(self, localctx:ExpressionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 15)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 14)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 13)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 12)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 11)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 10)
         




