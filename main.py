import sys

from lexer import lexer
from parser import parser

# Função para processar o código e gerar a AST
def parse_code(code):
    # O lexer é reaproveitado entre arquivos, então a contagem de linhas precisa
    # voltar para 1 a cada nova análise.
    lexer.lineno = 1
    ast_root = parser.parse(code, lexer=lexer)
    if ast_root:
        print("\nEstrutura da Árvore Sintática (AST):")
        ast_root.display()
    else:
        print("\nAST vazia ou falha na análise sintática.")
    return ast_root

# Lê um arquivo fonte e dispara a análise. Reusada tanto pelo modo com argumento
# quanto pelo loop interativo, para não duplicar o tratamento de erros.
def analisar_arquivo(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            code = file.read()
        print(f"\nConteúdo do arquivo:\n{code}\n")
        parse_code(code)
    except FileNotFoundError:
        print(f"Erro: Arquivo '{filename}' não encontrado.")
    except Exception as e:
        print(f"Erro: {e}")

# Ponto de entrada do programa
if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Modo direto: python main.py caminho/do/arquivo.py
        analisar_arquivo(sys.argv[1])
    else:
        # Modo interativo
        while True:
            filename = input("\nDigite o caminho do arquivo .py (ou 'sair' para encerrar): ").strip()
            if filename.lower() == 'sair':
                print("Encerrando o programa.")
                break
            analisar_arquivo(filename)
