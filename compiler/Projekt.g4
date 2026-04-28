grammar Projekt;

/** The start rule; begin parsing here. */
prog
    : statement+ EOF ;

statement
    : ';'         
    | declaration ';'              
    | expression ';'
    | read ';'
    | write ';'
    | block 
    | if 
    | while 
    | fopen ';'
    | fwrite ';'
    ;

declaration
    : primitive_type IDENTIFIER (',' IDENTIFIER)* ;

primitive_type
    : dtype=INT_TYPE
    | dtype=FLOAT_TYPE
    | dtype=BOOL_TYPE
    | dtype=STRING_TYPE
    | dtype=FILE_TYPE
    ;

expression
    : expression op=(MUL|DIV|MOD) expression      # mulDivMod
    | expression op=(ADD|SUB|CONCAT) expression   # addSubConcat
    | expression op=(LE|GE) expression            # geLe
    | expression op=(EQ|NEQ) expression           # eqNeq
    | expression op=AND expression                # and
    | expression op=OR expression                 # or
    | <assoc=right> IDENTIFIER op=ASS expression  # assignment
    | op=NOT expression                           # not
    | op=SUB expression                           # unaryMinus
    | '(' expression ')'                          # parens
    | INT                                         # int
    | IDENTIFIER                                  # id
    | FLOAT                                       # float
    | BOOL                                        # bool
    | STRING                                      # string
    ;

read
    : READ IDENTIFIER (',' IDENTIFIER)* ;

write
    : WRITE expression (',' expression)* ;

block
    : '{' statement+ '}' ;

if
    : IF '(' expression ')' statement (ELSE statement)? ;

while
    : WHILE '(' expression ')' statement ;

fopen
    : FOPEN IDENTIFIER STRING ;

fwrite
    : FWRITE IDENTIFIER expression (',' expression)* ;
      
INT_TYPE : 'int' ;
FLOAT_TYPE : 'float' ;
BOOL_TYPE : 'bool' ;
STRING_TYPE : 'string' ;
FILE_TYPE : 'file' ;
INT : [0-9]+ ;
FLOAT : [0-9]+ '.' [0-9]+ ;
BOOL : 'true' | 'false' ;
STRING : '"' (~["\r\n])* '"' ;
WHILE : 'while' ;
IF : 'if' ;
ELSE : 'else' ;
READ : 'read' ;
WRITE : 'write' ;
FWRITE : 'fwrite' ;
FOPEN : 'fopen' ;
IDENTIFIER : [a-zA-Z][a-zA-Z0-9]* ;
MUL : '*' ; 
DIV : '/' ;
ADD : '+' ;
SUB : '-' ;
MOD : '%' ;
CONCAT : '.' ;
LE : '<' ;
GE : '>' ;
ASS : '=' ;
EQ : '==' ;
NEQ : '!=' ;
AND : '&&' ;
OR : '||' ;
NOT : '!' ;
COMMENT : '//' ~[\r\n]* -> skip ;
WS : [ \t\r\n]+ -> skip ; // toss out whitespace