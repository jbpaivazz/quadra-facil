"""Interface de terminal para o sistema de cadastro."""

from src.aluno import Aluno
from src.coordenador import Coordenador
from src.professor import Professor
from src.sistema_cadastro import SistemaCadastro
from database.conexao import ErroBancoDados


def ler_inteiro(mensagem: str) -> int:
    while True:
        try:
            valor = int(input(mensagem))
            if valor < 0:
                raise ValueError
            return valor
        except ValueError:
            print("Digite um número inteiro maior ou igual a zero.")


def ler_altura() -> float:
    while True:
        try:
            valor = float(input("Altura em metros (ex.: 1.70): ").replace(",", "."))
            if valor <= 0:
                raise ValueError
            return valor
        except ValueError:
            print("Digite uma altura válida maior que zero.")


def cadastrar(sistema: SistemaCadastro) -> None:
    try:
        print("\nTipo: 1 - Aluno | 2 - Professor | 3 - Coordenador")
        tipo = input("Escolha: ").strip()
        nome = input("Nome: ").strip()
        idade = ler_inteiro("Idade: ")
        altura = ler_altura()

        if tipo == "1":
            pessoa = Aluno(nome, idade, altura, input("Matrícula: ").strip())
        elif tipo == "2":
            pessoa = Professor(nome, idade, altura, input("Disciplina: ").strip())
        elif tipo == "3":
            pessoa = Coordenador(nome, idade, altura, input("Setor: ").strip())
        else:
            print("Tipo inválido; cadastro cancelado.")
            return

        pessoa_id = sistema.cadastrarPessoa(pessoa)
        print(f"Cadastro realizado. ID: {pessoa_id}")
    except (TypeError, ValueError, ErroBancoDados) as erro:
        print(f"Não foi possível cadastrar: {erro}")


def listar(sistema: SistemaCadastro) -> None:
    pessoas = sistema.Listar()
    if not pessoas:
        print("\nNenhuma pessoa cadastrada.")
        return
    print("\nPessoas cadastradas:")
    for pessoa in pessoas:
        # A chamada ao mesmo método usa a implementação de cada subclasse.
        print(f"- ID {pessoa.id}: {pessoa.SeApresentar()}")


def editar(sistema: SistemaCadastro) -> None:
    try:
        pessoa_id = int(input("ID da pessoa que deseja atualizar: "))
        atual = sistema.buscarPorId(pessoa_id)
        if atual is None:
            print("Cadastro não encontrado.")
            return
        print(f"\nCadastro atual: {atual.SeApresentar()}")
        nome = input("Novo nome: ").strip()
        idade = ler_inteiro("Nova idade: ")
        altura = ler_altura()
        if isinstance(atual, Aluno):
            pessoa = Aluno(nome, idade, altura, input("Nova matrícula: ").strip())
        elif isinstance(atual, Professor):
            pessoa = Professor(nome, idade, altura, input("Nova disciplina: ").strip())
        else:
            pessoa = Coordenador(nome, idade, altura, input("Novo setor: ").strip())
        if sistema.atualizarPessoa(pessoa_id, pessoa):
            print("Cadastro atualizado.")
    except (ValueError, TypeError, ErroBancoDados) as erro:
        print(f"Não foi possível atualizar: {erro}")


def remover(sistema: SistemaCadastro) -> None:
    try:
        pessoa_id = int(input("ID da pessoa que deseja remover: "))
        if sistema.removerPessoa(pessoa_id):
            print("Cadastro removido.")
        else:
            print("Cadastro não encontrado.")
    except ValueError:
        print("Digite um ID numérico válido.")


def main() -> None:
    try:
        sistema = SistemaCadastro()
    except ErroBancoDados as erro:
        print(f"Não foi possível iniciar o banco de dados: {erro}")
        return
    while True:
        print("\n=== Sistema de Cadastro ===")
        print("1 - Cadastrar pessoa")
        print("2 - Listar pessoas")
        print("3 - Buscar por nome")
        print("4 - Buscar aluno por matrícula")
        print("5 - Atualizar cadastro por ID")
        print("6 - Remover cadastro por ID")
        print("0 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            cadastrar(sistema)
        elif opcao == "2":
            listar(sistema)
        elif opcao == "3":
            resultados = sistema.buscarPorNome(input("Nome ou parte do nome: "))
            if resultados:
                for pessoa in resultados:
                    print(pessoa.SeApresentar())
            else:
                print("Nenhuma pessoa encontrada.")
        elif opcao == "4":
            pessoa = sistema.buscarPorMatricula(input("Matrícula: "))
            print(pessoa.SeApresentar() if pessoa else "Aluno não encontrado.")
        elif opcao == "5":
            editar(sistema)
        elif opcao == "6":
            remover(sistema)
        elif opcao == "0":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
