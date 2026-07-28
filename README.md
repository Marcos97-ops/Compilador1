# Compilador1

Front-end de compilador (analisador léxico + sintático) escrito em Python com [PLY](https://www.dabeaz.com/ply/).
Lê um arquivo fonte, valida a sintaxe e imprime a árvore sintática (AST).

## Linguagem reconhecida

Atualmente a gramática aceita um ou mais comandos `print` com string literal:

```
print("Hello, World!")
print("segunda linha")
```

Gramática:

```
program        -> statement_list
statement_list -> statement_list statement | statement
statement      -> PRINT LPAREN STRING RPAREN
```

## Instalação

```bash
python -m venv .venv
.venv/Scripts/activate      # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Uso

```bash
python main.py
```

O programa pede o caminho de um arquivo fonte (ex.: `codigo.py`) e imprime a AST.
Digite `sair` para encerrar.

Saída para `codigo.py`:

```
Estrutura da Árvore Sintática (AST):
program: None
  print_statement: None
    string: "Hello, World!"
```

## Estrutura

| Arquivo      | Responsabilidade                                  |
|--------------|---------------------------------------------------|
| `lexer.py`   | Análise léxica — define os tokens                 |
| `parser.py`  | Análise sintática — gramática e construção da AST |
| `main.py`    | CLI: lê o arquivo e dispara a análise             |
| `codigo.py`  | Arquivo de exemplo para testar                    |

`parser.out` e `parsetab.py` são gerados pelo PLY em tempo de execução e não são versionados.
