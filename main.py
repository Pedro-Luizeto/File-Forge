
import os
from time import sleep
from pathlib import Path

# ==========================================
# CONFIGURAÇÕES
# ==========================================

LOGIN_EXEMPLO = 'Admin'
SENHA_EXEMPLO = '1204'

PASTA_BASE = Path('FileForge_Arquivos')
PASTA_BASE.mkdir(exist_ok=True)


# ==========================================
# FUNÇÕES AUXILIARES
# ==========================================

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')


def espaco():
    print()


def linha():
    print('━' * 45)


def aguardar():
    input('\nPressione ENTER para continuar...')


def cabecalho(titulo):
    limpar_terminal()
    print('╔═════════════════════════════════════════════╗')
    print('║                 FILE FORGE                  ║')
    print('╚═════════════════════════════════════════════╝')
    espaco()
    print(f'  {titulo}')
    linha()


def obter_nome(mensagem):
    nome = input(mensagem).strip()

    if not nome or nome in ('.', '..'):
        return None

    # Impede caminhos externos à pasta do projeto
    if '/' in nome or '\\' in nome:
        return None

    return nome


def criar_arquivo():
    cabecalho('CRIAR ARQUIVO')

    nome = obter_nome('> Digite o nome do arquivo: ')

    if nome is None:
        print('> Nome inválido!')
        return

    arquivo = PASTA_BASE / nome

    if arquivo.exists():
        print('> Já existe um arquivo ou pasta com esse nome!')
    else:
        arquivo.touch()
        print(f'> Arquivo {nome} criado com sucesso!')

    aguardar()


def criar_pasta():
    cabecalho('CRIAR PASTA')

    nome = obter_nome('> Digite o nome da pasta: ')

    if nome is None:
        print('> Nome inválido!')
        return

    pasta = PASTA_BASE / nome

    if pasta.exists():
        print('> Já existe um arquivo ou pasta com esse nome!')
    else:
        pasta.mkdir()
        print(f'> Pasta {nome} criada com sucesso!')

    aguardar()


def remover_arquivo():
    cabecalho('REMOVER ARQUIVO')

    nome = obter_nome('> Digite o nome do arquivo: ')

    if nome is None:
        print('> Nome inválido!')
        aguardar()
        return

    arquivo = PASTA_BASE / nome

    if arquivo.is_file():
        arquivo.unlink()
        print(f'> Arquivo {nome} removido com sucesso!')
    else:
        print('> Arquivo não encontrado!')

    aguardar()


def remover_pasta():
    cabecalho('REMOVER PASTA')

    nome = obter_nome('> Digite o nome da pasta: ')

    if nome is None:
        print('> Nome inválido!')
        aguardar()
        return

    pasta = PASTA_BASE / nome

    if not pasta.is_dir():
        print('> Pasta não encontrada!')
    else:
        try:
            pasta.rmdir()
            print('> Pasta removida com sucesso!')
        except OSError:
            print('> Não foi possível remover: a pasta não está vazia.')

    aguardar()


def escrever_arquivo_txt():
    cabecalho('ESCREVER ARQUIVO TXT')

    nome = obter_nome('> Digite o nome do arquivo (.txt): ')

    if nome is None or not nome.lower().endswith('.txt'):
        print('> Digite um nome válido com extensão .txt!')
        aguardar()
        return

    arquivo = PASTA_BASE / nome

    if arquivo.exists():
        print('> Esse arquivo já existe! A escrita foi cancelada para preservar seu conteúdo.')
        aguardar()
        return

    print('\n> Digite o conteúdo do arquivo:')
    texto = input('> ')

    try:
        with arquivo.open('x', encoding='utf-8') as f:
            f.write(texto)

        print('\n> Texto salvo com sucesso!')

    except FileExistsError:
        print('> O arquivo já existe!')

    aguardar()


def ler_arquivo():
    cabecalho('LEITOR DE ARQUIVOS TXT')

    arquivos = sorted(
        arquivo for arquivo in PASTA_BASE.glob('*.txt')
        if arquivo.is_file()
    )

    if not arquivos:
        print('> Nenhum arquivo TXT encontrado!')
        aguardar()
        return

    print('> ARQUIVOS DISPONÍVEIS:\n')

    for numero, arquivo in enumerate(arquivos, start=1):
        print(f'  [{numero}] {arquivo.name}')

    espaco()

    escolha = input('> Escolha o arquivo que deseja abrir: ')

    if not escolha.isdigit():
        print('> Digite apenas números!')
        aguardar()
        return

    escolha = int(escolha)

    if escolha < 1 or escolha > len(arquivos):
        print('> Opção inválida!')
        aguardar()
        return

    arquivo_escolhido = arquivos[escolha - 1]

    try:
        conteudo = arquivo_escolhido.read_text(encoding='utf-8')

        limpar_terminal()
        print(f'╔══ CONTEÚDO: {arquivo_escolhido.name} ══╗')
        linha()

        if conteudo:
            print(conteudo)
        else:
            print('> Este arquivo está vazio.')

        linha()

    except UnicodeDecodeError:
        print('> Não foi possível interpretar o conteúdo como texto UTF-8.')

    aguardar()


def listar_conteudo():
    cabecalho('EXPLORADOR DE ARQUIVOS')

    conteudos = sorted(PASTA_BASE.iterdir(), key=lambda item: item.name.lower())

    if not conteudos:
        print('> A pasta está vazia!')
    else:
        for item in conteudos:
            if item.is_dir():
                print(f'  [PASTA]  {item.name}')
            else:
                print(f'  [ARQUIVO] {item.name}')

    aguardar()


def login():
    tentativas = 3

    while tentativas > 0:
        cabecalho('AUTENTICAÇÃO')

        usuario = input('> Login: ')
        senha = input('> Senha: ')

        if usuario == LOGIN_EXEMPLO and senha == SENHA_EXEMPLO:
            print('\n> Acesso autorizado!')
            sleep(1)
            return True

        tentativas -= 1

        print('\n> Login ou senha incorretos!')
        print(f'> Tentativas restantes: {tentativas}')
        sleep(1)

    print('\n> Limite de tentativas atingido.')
    sleep(2)
    return False


def menu():
    while True:
        cabecalho('PAINEL PRINCIPAL')

        print('  GERENCIAMENTO')
        print('  [1] Criar arquivo')
        print('  [2] Criar pasta')
        print('  [3] Remover arquivo')
        print('  [4] Remover pasta')

        espaco()
        print('  DOCUMENTOS')
        print('  [5] Escrever arquivo TXT')
        print('  [6] Ler arquivo TXT')
        print('  [7] Listar arquivos e pastas')

        espaco()
        linha()
        print('  [0] Sair do File Forge')
        linha()

        escolha = input('\n> Escolha uma opção: ').strip()

        match escolha:
            case '1':
                criar_arquivo()

            case '2':
                criar_pasta()

            case '3':
                remover_arquivo()

            case '4':
                remover_pasta()

            case '5':
                escrever_arquivo_txt()

            case '6':
                ler_arquivo()

            case '7':
                listar_conteudo()

            case '0':
                limpar_terminal()
                print('> Obrigado por utilizar o FILE FORGE!')
                print('> Encerrando...')
                sleep(1)
                break

            case _:
                print('\n> Opção inválida!')
                sleep(1)


def main():
    limpar_terminal()

    print('> INICIANDO FILE FORGE...')
    sleep(1)

    if login():
        menu()
    else:
        print('> Acesso bloqueado.')


if __name__ == '__main__':
    main()
