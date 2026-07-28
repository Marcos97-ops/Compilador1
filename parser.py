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

def p_statement_print(p):
    'statement : PRINT LPAREN STRING RPAREN'
    print_node = NaryTreeNode("print_statement")
    print_node.add_child(NaryTreeNode("string", p[3]))
    p[0] = print_node

def p_error(p):
    if p:
        print(f"Erro de sintaxe: token inesperado {p.type} ('{p.value}') na linha {p.lineno}")
    else:
        print("Erro de sintaxe: fim inesperado da entrada.")

# Construção do parser
parser = yacc.yacc()
