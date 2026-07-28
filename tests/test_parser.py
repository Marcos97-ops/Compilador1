from lexer import lexer
from parser import parser


def parse(code):
    """Reseta o lexer antes de cada análise, como main.parse_code faz."""
    lexer.lineno = 1
    return parser.parse(code, lexer=lexer)


def test_print_simples():
    ast = parse('print("ola")')
    assert ast.node_type == "program"
    assert len(ast.children) == 1
    print_node = ast.children[0]
    assert print_node.node_type == "print_statement"
    assert print_node.children[0].node_type == "string"
    assert print_node.children[0].value == "ola"


def test_atribuicao_simples():
    ast = parse('x = 1')
    assign = ast.children[0]
    assert assign.node_type == "assignment"
    assert assign.value == "x"
    assert assign.children[0].node_type == "number"
    assert assign.children[0].value == 1


def test_multiplicacao_tem_precedencia_sobre_soma():
    # 2 + 3 * 4  ->  binop(+, 2, binop(*, 3, 4))
    ast = parse('x = 2 + 3 * 4')
    expr = ast.children[0].children[0]
    assert expr.node_type == "binop"
    assert expr.value == "+"
    assert expr.children[0].node_type == "number"
    assert expr.children[0].value == 2
    assert expr.children[1].node_type == "binop"
    assert expr.children[1].value == "*"


def test_associatividade_a_esquerda():
    # 1 - 2 - 3  ->  binop(-, binop(-, 1, 2), 3)
    ast = parse('x = 1 - 2 - 3')
    expr = ast.children[0].children[0]
    assert expr.value == "-"
    assert expr.children[0].node_type == "binop"
    assert expr.children[0].value == "-"
    assert expr.children[1].node_type == "number"
    assert expr.children[1].value == 3


def test_parenteses_sobrepoe_precedencia():
    # (2 + 3) * 4  ->  binop(*, binop(+, 2, 3), 4)
    ast = parse('x = (2 + 3) * 4')
    expr = ast.children[0].children[0]
    assert expr.value == "*"
    assert expr.children[0].node_type == "binop"
    assert expr.children[0].value == "+"


def test_menos_unario():
    ast = parse('x = -1 + 2')
    expr = ast.children[0].children[0]
    assert expr.node_type == "binop"
    assert expr.value == "+"
    assert expr.children[0].node_type == "unaryop"
    assert expr.children[0].value == "-"
    assert expr.children[0].children[0].value == 1


def test_identificador_em_expressao():
    ast = parse('y = x + 1')
    expr = ast.children[0].children[0]
    assert expr.children[0].node_type == "identifier"
    assert expr.children[0].value == "x"


def test_multiplos_statements():
    ast = parse('x = 1\ny = 2\nprint(x)')
    assert [c.node_type for c in ast.children] == [
        "assignment",
        "assignment",
        "print_statement",
    ]


def test_entrada_invalida_devolve_none(capsys):
    assert parse('x = ') is None
    assert parse('print(@)') is None
    assert parse('2 + + 3') is None
