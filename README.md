# Compilador1

Front-end de compilador (analisador léxico + sintático) escrito em Python com [PLY](https://www.dabeaz.com/ply/).
Lê um arquivo fonte, valida a sintaxe e imprime a árvore sintática (AST).

## Linguagem reconhecida

A gramática aceita atribuições, `print` e expressões aritméticas com inteiros,
com precedência de operadores, parênteses, menos unário e comentários de linha (`#`):

```python
# comentario
x = 2 + 3 * 4
y = (x - 2) / 2
print("resultado:")
print(-x + 1)
```

Gramática:

```
program         -> statement_list
statement_list  -> statement_list statement | statement
statement       -> assignment | print_statement
assignment      -> NAME ASSIGN expression
print_statement -> PRINT LPAREN expression RPAREN
expression      -> expression PLUS expression
                 | expression MINUS expression
                 | expression TIMES expression
                 | expression DIVIDE expression
                 | MINUS expression        (menos unário)
                 | LPAREN expression RPAREN
                 | NUMBER | STRING | NAME
```

`print` é uma palavra reservada: identificadores como `printer` continuam sendo `NAME`
normalmente. Nesta fase o compilador só monta e imprime a AST — não há análise
semântica nem execução (isso fica para uma fase futura).

## Instalação

```bash
python -m venv .venv
.venv/Scripts/activate      # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Uso

```bash
python main.py caminho/do/arquivo.py   # analisa o arquivo direto e sai
python main.py                         # modo interativo, pede o caminho no prompt
```

No modo interativo, digite `sair` para encerrar.

Saída para o `codigo.py` de exemplo:

```
Estrutura da Árvore Sintática (AST):
program: None
  assignment: x
    binop: +
      number: 2
      binop: *
        number: 3
        number: 4
  assignment: y
    binop: /
      binop: -
        identifier: x
        number: 2
      number: 2
  print_statement: None
    string: resultado:
  print_statement: None
    binop: +
      unaryop: -
        identifier: x
      number: 1
```

### Tipos de nó da AST

| `node_type`       | `value`             | filhos          |
|--------------------|---------------------|------------------|
| `program`          | —                    | statements       |
| `assignment`        | nome da variável     | 1 (expressão)    |
| `print_statement`   | —                    | 1 (expressão)    |
| `binop`             | operador (`+ - * /`) | 2 (esq., dir.)   |
| `unaryop`           | `-`                  | 1                |
| `number`            | valor inteiro        | 0                |
| `string`            | texto sem aspas      | 0                |
| `identifier`        | nome da variável     | 0                |

## Testes

```bash
pytest
```

`tests/test_lexer.py` cobre tokenização (incluindo a palavra reservada `print` vs.
identificadores como `printer`) e `tests/test_parser.py` cobre precedência,
associatividade, parênteses, menos unário e casos de erro.

## Estrutura

| Arquivo/pasta   | Responsabilidade                                    |
|------------------|------------------------------------------------------|
| `lexer.py`       | Análise léxica — tokens, palavras reservadas         |
| `parser.py`      | Análise sintática — gramática, precedência e AST     |
| `main.py`        | CLI: lê o arquivo (por argumento ou interativo)      |
| `codigo.py`      | Arquivo de exemplo para testar                       |
| `tests/`         | Suíte pytest do lexer e do parser                    |

`parser.out` e `parsetab.py` são gerados pelo PLY em tempo de execução e não são versionados.
