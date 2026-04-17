grammar WhileLang;

program: statement+ EOF;

statement
    : declaration
    | assignment
    | whileStatement
    | ifStatement
    | breakStatement
    | continueStatement
    ;

declaration: varType ID ('=' expr)? SEMI;

varType: INT_TYPE | STRING_TYPE;

assignment: ID ASSIGN expr SEMI;

whileStatement: WHILE LPAREN condition RPAREN LBRACE statement* RBRACE;

ifStatement: IF LPAREN condition RPAREN LBRACE statement* RBRACE (ELSE LBRACE statement* RBRACE)?;

breakStatement: BREAK SEMI;

continueStatement: CONTINUE SEMI;

condition
    : expr
    | expr (GT | LT | EQ | NE) expr
    ;

expr
    : ID                                       #idExpr
    | NUMBER                                   #numberExpr
    | STRING                                   #stringExpr
    | expr (GT | LT | EQ | NE) expr            #comparisonExpr
    | expr (PLUS | MINUS | MUL | DIV) expr     #arithmeticExpr
    | LPAREN expr RPAREN                       #parenExpr
    ;

INT_TYPE: 'int';
STRING_TYPE: 'string';
WHILE: 'while';
IF: 'if';
ELSE: 'else';
BREAK: 'break';
CONTINUE: 'continue';

LPAREN: '(';
RPAREN: ')';
LBRACE: '{';
RBRACE: '}';
SEMI: ';';
ASSIGN: '=';

GT: '>';
LT: '<';
EQ: '==';
NE: '!=';

PLUS: '+';
MINUS: '-';
MUL: '*';
DIV: '/';

STRING: '"' (~["\r\n])* '"';
ID: [a-zA-Z_][a-zA-Z_0-9]*;
NUMBER: [0-9]+;

WS: [ \t\r\n]+ -> skip;
COMMENT: '//' ~[\r\n]* -> skip;