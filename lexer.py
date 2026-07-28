import ply.lex as lex

# Palavras reservadas. Elas são reconhecidas pela mesma regra dos identificadores e
# reclassificadas em t_NAME — se 'print' fosse uma regra própria, 'printer' seria
# tokenizado como PRINT seguido de NAME('er').
reserved = {
    'print': 'PRINT',
}

# Lista de tokens
tokens = [
    'NAME',
    'NUMBER',
    'STRING',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'ASSIGN',
    'LPAREN',
    'RPAREN',
] + list(reserved.values())

# Regras de expressões regulares para os tokens simples
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_ASSIGN = r'='
t_LPAREN = r'\('
t_RPAREN = r'\)'

# Ignorar espaços em branco e tabulações
t_ignore = ' \t'

def t_NAME(t):
    r'[A-Za-z_][A-Za-z0-9_]*'
    t.type = reserved.get(t.value, 'NAME')
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_STRING(t):
    r'"[^"\n]*"'
    t.value = t.value[1:-1]  # Remove as aspas delimitadoras
    return t

# Comentários de linha são descartados (a função não retorna token)
def t_comment(t):
    r'\#.*'
    pass

# Contagem de linhas para mensagens de erro
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Mensagem de erro léxico
def t_error(t):
    print(f"Erro léxico: '{t.value[0]}' na linha {t.lexer.lineno}")
    t.lexer.skip(1)

# Construção do lexer
lexer = lex.lex()
