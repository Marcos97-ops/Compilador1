from lexer import lexer


def tokenize(code):
    """Reseta o lexer (singleton de módulo do PLY) e devolve a lista de tokens."""
    lexer.lineno = 1
    lexer.input(code)
    return list(lexer)


def token_pairs(code):
    """Lista de (tipo, valor) para facilitar as asserções."""
    return [(tok.type, tok.value) for tok in tokenize(code)]


def test_print_e_parenteses():
    assert token_pairs('print()') == [
        ('PRINT', 'print'),
        ('LPAREN', '('),
        ('RPAREN', ')'),
    ]


def test_print_e_palavra_reservada_mas_printer_nao_e():
    # 'print' deve virar PRINT; um identificador que começa com 'print' não pode.
    assert token_pairs('print')[0] == ('PRINT', 'print')
    assert token_pairs('printer')[0] == ('NAME', 'printer')


def test_numero_vira_int():
    tokens = token_pairs('42')
    assert tokens == [('NUMBER', 42)]
    assert isinstance(tokens[0][1], int)


def test_string_perde_as_aspas():
    tokens = token_pairs('"ola mundo"')
    assert tokens == [('STRING', 'ola mundo')]


def test_operadores_e_atribuicao():
    assert token_pairs('x = 1 + 2 - 3 * 4 / 5') == [
        ('NAME', 'x'),
        ('ASSIGN', '='),
        ('NUMBER', 1),
        ('PLUS', '+'),
        ('NUMBER', 2),
        ('MINUS', '-'),
        ('NUMBER', 3),
        ('TIMES', '*'),
        ('NUMBER', 4),
        ('DIVIDE', '/'),
        ('NUMBER', 5),
    ]


def test_comentario_e_ignorado():
    assert token_pairs('# isso e um comentario\nx = 1') == [
        ('NAME', 'x'),
        ('ASSIGN', '='),
        ('NUMBER', 1),
    ]


def test_contagem_de_linha_apos_comentario_e_newline():
    lexer.lineno = 1
    lexer.input('# comentario\nx = 1')
    toks = list(lexer)
    # 'x' está na segunda linha
    assert toks[0].lineno == 2
