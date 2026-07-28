import ply.yacc as yacc
from lexer import tokens

# Classe para nós da árvore
class NaryTreeNode:
    def __init__(self, node_type, value=None):
        self.node_type = node_type
        self.value = value
        self.children = []

    def add_child(self, child):
        self.children.append(child)

    def display(self, level=0):
        indent = "  " * level
        print(f"{indent}{self.node_type}: {self.value}")
        for child in self.children:
            child.display(level + 1)

# Precedência de operadores: TIMES/DIVIDE amarram mais forte que PLUS/MINUS, e
# UMINUS (menos unário) amarra mais forte que todos os binários.
precedence = (
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
    ('right', 'UMINUS'),
)

# Regras de gramática
def p_program(p):
    'program : statement_list'
    program_node = NaryTreeNode("program")
    for statement in p[1]:
        program_node.add_child(statement)
    p[0] = program_node

# Acumula os statements numa lista Python; a montagem da AST fica em p_program
def p_statement_list_multiple(p):
    'statement_list : statement_list statement'
    p[0] = p[1] + [p[2]]

def p_statement_list_single(p):
    'statement_list : statement'
    p[0] = [p[1]]

def p_statement_assignment(p):
    'statement : NAME ASSIGN expression'
    assign_node = NaryTreeNode("assignment", p[1])
    assign_node.add_child(p[3])
    p[0] = assign_node

def p_statement_print(p):
    'statement : PRINT LPAREN expression RPAREN'
    print_node = NaryTreeNode("print_statement")
    print_node.add_child(p[3])
    p[0] = print_node

def p_expression_binop(p):
    '''expression : expression PLUS expression
                   | expression MINUS expression
                   | expression TIMES expression
                   | expression DIVIDE expression'''
    node = NaryTreeNode("binop", p[2])
    node.add_child(p[1])
    node.add_child(p[3])
    p[0] = node

def p_expression_uminus(p):
    'expression : MINUS expression %prec UMINUS'
    node = NaryTreeNode("unaryop", "-")
    node.add_child(p[2])
    p[0] = node

def p_expression_group(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]

def p_expression_number(p):
    'expression : NUMBER'
    p[0] = NaryTreeNode("number", p[1])

def p_expression_string(p):
    'expression : STRING'
    p[0] = NaryTreeNode("string", p[1])

def p_expression_name(p):
    'expression : NAME'
    p[0] = NaryTreeNode("identifier", p[1])

def p_error(p):
    if p:
        print(f"Erro de sintaxe: token inesperado {p.type} ('{p.value}') na linha {p.lineno}")
    else:
        print("Erro de sintaxe: fim inesperado da entrada.")

# Construção do parser
parser = yacc.yacc()
