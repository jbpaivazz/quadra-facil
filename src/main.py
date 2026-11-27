"""Interface de terminal para o sistema de cadastro."""

from src.aluno import Aluno
from src.coordenador import Coordenador
from src.professor import Professor
from src.sistema_cadastro import SistemaCadastro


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

    try:
        sistema.cadastrarPessoa(pessoa)
        print("Cadastro realizado.")
    except (TypeError, ValueError) as erro:
        print(f"Não foi possível cadastrar: {erro}")


def listar(sistema: SistemaCadastro) -> None:
    pessoas = sistema.Listar()
    if not pessoas:
        print("\nNenhuma pessoa cadastrada.")
        return
    print("\nPessoas cadastradas:")
    for pessoa in pessoas:
        # A chamada ao mesmo método usa a implementação de cada subclasse.
        print(f"- {pessoa.SeApresentar()}")


def main() -> None:
    sistema = SistemaCadastro()
    while True:
        print("\n=== Sistema de Cadastro ===")
        print("1 - Cadastrar pessoa")
        print("2 - Listar pessoas")
        print("3 - Buscar por nome")
        print("4 - Buscar aluno por matrícula")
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
        elif opcao == "0":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
