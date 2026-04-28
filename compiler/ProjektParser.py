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
        4,1,39,169,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,1,0,4,0,26,8,0,11,
        0,12,0,27,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,1,54,8,1,1,2,1,2,1,2,
        1,2,5,2,60,8,2,10,2,12,2,63,9,2,1,3,1,3,1,3,1,3,1,3,3,3,70,8,3,1,
        4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,
        4,3,4,89,8,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,
        1,4,1,4,1,4,1,4,1,4,5,4,109,8,4,10,4,12,4,112,9,4,1,5,1,5,1,5,1,
        5,5,5,118,8,5,10,5,12,5,121,9,5,1,6,1,6,1,6,1,6,5,6,127,8,6,10,6,
        12,6,130,9,6,1,7,1,7,4,7,134,8,7,11,7,12,7,135,1,7,1,7,1,8,1,8,1,
        8,1,8,1,8,1,8,1,8,3,8,147,8,8,1,9,1,9,1,9,1,9,1,9,1,9,1,10,1,10,
        1,10,1,10,1,11,1,11,1,11,1,11,1,11,5,11,164,8,11,10,11,12,11,167,
        9,11,1,11,0,1,8,12,0,2,4,6,8,10,12,14,16,18,20,22,0,4,2,0,24,25,
        28,28,2,0,26,27,29,29,1,0,30,31,1,0,33,34,190,0,25,1,0,0,0,2,53,
        1,0,0,0,4,55,1,0,0,0,6,69,1,0,0,0,8,88,1,0,0,0,10,113,1,0,0,0,12,
        122,1,0,0,0,14,131,1,0,0,0,16,139,1,0,0,0,18,148,1,0,0,0,20,154,
        1,0,0,0,22,158,1,0,0,0,24,26,3,2,1,0,25,24,1,0,0,0,26,27,1,0,0,0,
        27,25,1,0,0,0,27,28,1,0,0,0,28,29,1,0,0,0,29,30,5,0,0,1,30,1,1,0,
        0,0,31,54,5,1,0,0,32,33,3,4,2,0,33,34,5,1,0,0,34,54,1,0,0,0,35,36,
        3,8,4,0,36,37,5,1,0,0,37,54,1,0,0,0,38,39,3,10,5,0,39,40,5,1,0,0,
        40,54,1,0,0,0,41,42,3,12,6,0,42,43,5,1,0,0,43,54,1,0,0,0,44,54,3,
        14,7,0,45,54,3,16,8,0,46,54,3,18,9,0,47,48,3,20,10,0,48,49,5,1,0,
        0,49,54,1,0,0,0,50,51,3,22,11,0,51,52,5,1,0,0,52,54,1,0,0,0,53,31,
        1,0,0,0,53,32,1,0,0,0,53,35,1,0,0,0,53,38,1,0,0,0,53,41,1,0,0,0,
        53,44,1,0,0,0,53,45,1,0,0,0,53,46,1,0,0,0,53,47,1,0,0,0,53,50,1,
        0,0,0,54,3,1,0,0,0,55,56,3,6,3,0,56,61,5,23,0,0,57,58,5,2,0,0,58,
        60,5,23,0,0,59,57,1,0,0,0,60,63,1,0,0,0,61,59,1,0,0,0,61,62,1,0,
        0,0,62,5,1,0,0,0,63,61,1,0,0,0,64,70,5,7,0,0,65,70,5,8,0,0,66,70,
        5,9,0,0,67,70,5,10,0,0,68,70,5,11,0,0,69,64,1,0,0,0,69,65,1,0,0,
        0,69,66,1,0,0,0,69,67,1,0,0,0,69,68,1,0,0,0,70,7,1,0,0,0,71,72,6,
        4,-1,0,72,73,5,23,0,0,73,74,5,32,0,0,74,89,3,8,4,9,75,76,5,37,0,
        0,76,89,3,8,4,8,77,78,5,27,0,0,78,89,3,8,4,7,79,80,5,3,0,0,80,81,
        3,8,4,0,81,82,5,4,0,0,82,89,1,0,0,0,83,89,5,12,0,0,84,89,5,23,0,
        0,85,89,5,13,0,0,86,89,5,14,0,0,87,89,5,15,0,0,88,71,1,0,0,0,88,
        75,1,0,0,0,88,77,1,0,0,0,88,79,1,0,0,0,88,83,1,0,0,0,88,84,1,0,0,
        0,88,85,1,0,0,0,88,86,1,0,0,0,88,87,1,0,0,0,89,110,1,0,0,0,90,91,
        10,15,0,0,91,92,7,0,0,0,92,109,3,8,4,16,93,94,10,14,0,0,94,95,7,
        1,0,0,95,109,3,8,4,15,96,97,10,13,0,0,97,98,7,2,0,0,98,109,3,8,4,
        14,99,100,10,12,0,0,100,101,7,3,0,0,101,109,3,8,4,13,102,103,10,
        11,0,0,103,104,5,35,0,0,104,109,3,8,4,12,105,106,10,10,0,0,106,107,
        5,36,0,0,107,109,3,8,4,11,108,90,1,0,0,0,108,93,1,0,0,0,108,96,1,
        0,0,0,108,99,1,0,0,0,108,102,1,0,0,0,108,105,1,0,0,0,109,112,1,0,
        0,0,110,108,1,0,0,0,110,111,1,0,0,0,111,9,1,0,0,0,112,110,1,0,0,
        0,113,114,5,19,0,0,114,119,5,23,0,0,115,116,5,2,0,0,116,118,5,23,
        0,0,117,115,1,0,0,0,118,121,1,0,0,0,119,117,1,0,0,0,119,120,1,0,
        0,0,120,11,1,0,0,0,121,119,1,0,0,0,122,123,5,20,0,0,123,128,3,8,
        4,0,124,125,5,2,0,0,125,127,3,8,4,0,126,124,1,0,0,0,127,130,1,0,
        0,0,128,126,1,0,0,0,128,129,1,0,0,0,129,13,1,0,0,0,130,128,1,0,0,
        0,131,133,5,5,0,0,132,134,3,2,1,0,133,132,1,0,0,0,134,135,1,0,0,
        0,135,133,1,0,0,0,135,136,1,0,0,0,136,137,1,0,0,0,137,138,5,6,0,
        0,138,15,1,0,0,0,139,140,5,17,0,0,140,141,5,3,0,0,141,142,3,8,4,
        0,142,143,5,4,0,0,143,146,3,2,1,0,144,145,5,18,0,0,145,147,3,2,1,
        0,146,144,1,0,0,0,146,147,1,0,0,0,147,17,1,0,0,0,148,149,5,16,0,
        0,149,150,5,3,0,0,150,151,3,8,4,0,151,152,5,4,0,0,152,153,3,2,1,
        0,153,19,1,0,0,0,154,155,5,22,0,0,155,156,5,23,0,0,156,157,5,15,
        0,0,157,21,1,0,0,0,158,159,5,21,0,0,159,160,5,23,0,0,160,165,3,8,
        4,0,161,162,5,2,0,0,162,164,3,8,4,0,163,161,1,0,0,0,164,167,1,0,
        0,0,165,163,1,0,0,0,165,166,1,0,0,0,166,23,1,0,0,0,167,165,1,0,0,
        0,12,27,53,61,69,88,108,110,119,128,135,146,165
    ]

class ProjektParser ( Parser ):

    grammarFileName = "Projekt.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "';'", "','", "'('", "')'", "'{'", "'}'", 
                     "'int'", "'float'", "'bool'", "'string'", "'file'", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'while'", "'if'", "'else'", "'read'", "'write'", "'fwrite'", 
                     "'fopen'", "<INVALID>", "'*'", "'/'", "'+'", "'-'", 
                     "'%'", "'.'", "'<'", "'>'", "'='", "'=='", "'!='", 
                     "'&&'", "'||'", "'!'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "INT_TYPE", 
                      "FLOAT_TYPE", "BOOL_TYPE", "STRING_TYPE", "FILE_TYPE", 
                      "INT", "FLOAT", "BOOL", "STRING", "WHILE", "IF", "ELSE", 
                      "READ", "WRITE", "FWRITE", "FOPEN", "IDENTIFIER", 
                      "MUL", "DIV", "ADD", "SUB", "MOD", "CONCAT", "LE", 
                      "GE", "ASS", "EQ", "NEQ", "AND", "OR", "NOT", "COMMENT", 
                      "WS" ]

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
    RULE_fopen = 10
    RULE_fwrite = 11

    ruleNames =  [ "prog", "statement", "declaration", "primitive_type", 
                   "expression", "read", "write", "block", "if", "while", 
                   "fopen", "fwrite" ]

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
    FILE_TYPE=11
    INT=12
    FLOAT=13
    BOOL=14
    STRING=15
    WHILE=16
    IF=17
    ELSE=18
    READ=19
    WRITE=20
    FWRITE=21
    FOPEN=22
    IDENTIFIER=23
    MUL=24
    DIV=25
    ADD=26
    SUB=27
    MOD=28
    CONCAT=29
    LE=30
    GE=31
    ASS=32
    EQ=33
    NEQ=34
    AND=35
    OR=36
    NOT=37
    COMMENT=38
    WS=39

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

        def EOF(self):
            return self.getToken(ProjektParser.EOF, 0)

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
            self.state = 25 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 24
                self.statement()
                self.state = 27 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 137589686186) != 0)):
                    break

            self.state = 29
            self.match(ProjektParser.EOF)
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


        def fopen(self):
            return self.getTypedRuleContext(ProjektParser.FopenContext,0)


        def fwrite(self):
            return self.getTypedRuleContext(ProjektParser.FwriteContext,0)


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
            self.state = 53
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 31
                self.match(ProjektParser.T__0)
                pass
            elif token in [7, 8, 9, 10, 11]:
                self.enterOuterAlt(localctx, 2)
                self.state = 32
                self.declaration()
                self.state = 33
                self.match(ProjektParser.T__0)
                pass
            elif token in [3, 12, 13, 14, 15, 23, 27, 37]:
                self.enterOuterAlt(localctx, 3)
                self.state = 35
                self.expression(0)
                self.state = 36
                self.match(ProjektParser.T__0)
                pass
            elif token in [19]:
                self.enterOuterAlt(localctx, 4)
                self.state = 38
                self.read()
                self.state = 39
                self.match(ProjektParser.T__0)
                pass
            elif token in [20]:
                self.enterOuterAlt(localctx, 5)
                self.state = 41
                self.write()
                self.state = 42
                self.match(ProjektParser.T__0)
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 6)
                self.state = 44
                self.block()
                pass
            elif token in [17]:
                self.enterOuterAlt(localctx, 7)
                self.state = 45
                self.if_()
                pass
            elif token in [16]:
                self.enterOuterAlt(localctx, 8)
                self.state = 46
                self.while_()
                pass
            elif token in [22]:
                self.enterOuterAlt(localctx, 9)
                self.state = 47
                self.fopen()
                self.state = 48
                self.match(ProjektParser.T__0)
                pass
            elif token in [21]:
                self.enterOuterAlt(localctx, 10)
                self.state = 50
                self.fwrite()
                self.state = 51
                self.match(ProjektParser.T__0)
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
            self.state = 55
            self.primitive_type()
            self.state = 56
            self.match(ProjektParser.IDENTIFIER)
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 57
                self.match(ProjektParser.T__1)
                self.state = 58
                self.match(ProjektParser.IDENTIFIER)
                self.state = 63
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

        def FILE_TYPE(self):
            return self.getToken(ProjektParser.FILE_TYPE, 0)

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
            self.state = 69
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                self.enterOuterAlt(localctx, 1)
                self.state = 64
                localctx.dtype = self.match(ProjektParser.INT_TYPE)
                pass
            elif token in [8]:
                self.enterOuterAlt(localctx, 2)
                self.state = 65
                localctx.dtype = self.match(ProjektParser.FLOAT_TYPE)
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 3)
                self.state = 66
                localctx.dtype = self.match(ProjektParser.BOOL_TYPE)
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 4)
                self.state = 67
                localctx.dtype = self.match(ProjektParser.STRING_TYPE)
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 5)
                self.state = 68
                localctx.dtype = self.match(ProjektParser.FILE_TYPE)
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
            self.state = 88
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                localctx = ProjektParser.AssignmentContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 72
                self.match(ProjektParser.IDENTIFIER)
                self.state = 73
                localctx.op = self.match(ProjektParser.ASS)
                self.state = 74
                self.expression(9)
                pass

            elif la_ == 2:
                localctx = ProjektParser.NotContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 75
                localctx.op = self.match(ProjektParser.NOT)
                self.state = 76
                self.expression(8)
                pass

            elif la_ == 3:
                localctx = ProjektParser.UnaryMinusContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 77
                localctx.op = self.match(ProjektParser.SUB)
                self.state = 78
                self.expression(7)
                pass

            elif la_ == 4:
                localctx = ProjektParser.ParensContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 79
                self.match(ProjektParser.T__2)
                self.state = 80
                self.expression(0)
                self.state = 81
                self.match(ProjektParser.T__3)
                pass

            elif la_ == 5:
                localctx = ProjektParser.IntContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 83
                self.match(ProjektParser.INT)
                pass

            elif la_ == 6:
                localctx = ProjektParser.IdContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 84
                self.match(ProjektParser.IDENTIFIER)
                pass

            elif la_ == 7:
                localctx = ProjektParser.FloatContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 85
                self.match(ProjektParser.FLOAT)
                pass

            elif la_ == 8:
                localctx = ProjektParser.BoolContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 86
                self.match(ProjektParser.BOOL)
                pass

            elif la_ == 9:
                localctx = ProjektParser.StringContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 87
                self.match(ProjektParser.STRING)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 110
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 108
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
                    if la_ == 1:
                        localctx = ProjektParser.MulDivModContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 90
                        if not self.precpred(self._ctx, 15):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 15)")
                        self.state = 91
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 318767104) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 92
                        self.expression(16)
                        pass

                    elif la_ == 2:
                        localctx = ProjektParser.AddSubConcatContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 93
                        if not self.precpred(self._ctx, 14):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 14)")
                        self.state = 94
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 738197504) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 95
                        self.expression(15)
                        pass

                    elif la_ == 3:
                        localctx = ProjektParser.GeLeContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 96
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 97
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==30 or _la==31):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 98
                        self.expression(14)
                        pass

                    elif la_ == 4:
                        localctx = ProjektParser.EqNeqContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 99
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 100
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==33 or _la==34):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 101
                        self.expression(13)
                        pass

                    elif la_ == 5:
                        localctx = ProjektParser.AndContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 102
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 103
                        localctx.op = self.match(ProjektParser.AND)
                        self.state = 104
                        self.expression(12)
                        pass

                    elif la_ == 6:
                        localctx = ProjektParser.OrContext(self, ProjektParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 105
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 106
                        localctx.op = self.match(ProjektParser.OR)
                        self.state = 107
                        self.expression(11)
                        pass

             
                self.state = 112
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
            self.state = 113
            self.match(ProjektParser.READ)
            self.state = 114
            self.match(ProjektParser.IDENTIFIER)
            self.state = 119
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 115
                self.match(ProjektParser.T__1)
                self.state = 116
                self.match(ProjektParser.IDENTIFIER)
                self.state = 121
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
            self.state = 122
            self.match(ProjektParser.WRITE)
            self.state = 123
            self.expression(0)
            self.state = 128
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 124
                self.match(ProjektParser.T__1)
                self.state = 125
                self.expression(0)
                self.state = 130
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
            self.state = 131
            self.match(ProjektParser.T__4)
            self.state = 133 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 132
                self.statement()
                self.state = 135 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 137589686186) != 0)):
                    break

            self.state = 137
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
            self.state = 139
            self.match(ProjektParser.IF)
            self.state = 140
            self.match(ProjektParser.T__2)
            self.state = 141
            self.expression(0)
            self.state = 142
            self.match(ProjektParser.T__3)
            self.state = 143
            self.statement()
            self.state = 146
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
            if la_ == 1:
                self.state = 144
                self.match(ProjektParser.ELSE)
                self.state = 145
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
            self.state = 148
            self.match(ProjektParser.WHILE)
            self.state = 149
            self.match(ProjektParser.T__2)
            self.state = 150
            self.expression(0)
            self.state = 151
            self.match(ProjektParser.T__3)
            self.state = 152
            self.statement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FopenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FOPEN(self):
            return self.getToken(ProjektParser.FOPEN, 0)

        def IDENTIFIER(self):
            return self.getToken(ProjektParser.IDENTIFIER, 0)

        def STRING(self):
            return self.getToken(ProjektParser.STRING, 0)

        def getRuleIndex(self):
            return ProjektParser.RULE_fopen

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFopen" ):
                listener.enterFopen(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFopen" ):
                listener.exitFopen(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFopen" ):
                return visitor.visitFopen(self)
            else:
                return visitor.visitChildren(self)




    def fopen(self):

        localctx = ProjektParser.FopenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_fopen)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 154
            self.match(ProjektParser.FOPEN)
            self.state = 155
            self.match(ProjektParser.IDENTIFIER)
            self.state = 156
            self.match(ProjektParser.STRING)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FwriteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FWRITE(self):
            return self.getToken(ProjektParser.FWRITE, 0)

        def IDENTIFIER(self):
            return self.getToken(ProjektParser.IDENTIFIER, 0)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjektParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjektParser.ExpressionContext,i)


        def getRuleIndex(self):
            return ProjektParser.RULE_fwrite

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFwrite" ):
                listener.enterFwrite(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFwrite" ):
                listener.exitFwrite(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFwrite" ):
                return visitor.visitFwrite(self)
            else:
                return visitor.visitChildren(self)




    def fwrite(self):

        localctx = ProjektParser.FwriteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_fwrite)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 158
            self.match(ProjektParser.FWRITE)
            self.state = 159
            self.match(ProjektParser.IDENTIFIER)
            self.state = 160
            self.expression(0)
            self.state = 165
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 161
                self.match(ProjektParser.T__1)
                self.state = 162
                self.expression(0)
                self.state = 167
                self._errHandler.sync(self)
                _la = self._input.LA(1)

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
         




