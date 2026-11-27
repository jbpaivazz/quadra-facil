"""Gerenciamento em memória das pessoas cadastradas."""

from src.aluno import Aluno
from src.pessoa import Pessoa


class SistemaCadastro:
    def __init__(self) -> None:
        self.__pessoas: list[Pessoa] = []

    def cadastrarPessoa(self, pessoa: Pessoa) -> None:
        if not isinstance(pessoa, Pessoa):
            raise TypeError("O cadastro aceita somente objetos do tipo Pessoa.")
        if isinstance(pessoa, Aluno) and self.buscarPorMatricula(pessoa.matricula):
            raise ValueError("Já existe um aluno com essa matrícula.")
        self.__pessoas.append(pessoa)

    def Listar(self) -> list[Pessoa]:
        """Devolve uma cópia para evitar alterações externas na coleção."""
        return self.__pessoas.copy()

    def buscarPorNome(self, nome: str) -> list[Pessoa]:
        consulta = nome.strip().casefold()
        if not consulta:
            return []
        return [pessoa for pessoa in self.__pessoas if consulta in pessoa.nome.casefold()]

    def buscarPorMatricula(self, matricula: str) -> Aluno | None:
        consulta = matricula.strip().casefold()
        for pessoa in self.__pessoas:
            if isinstance(pessoa, Aluno) and pessoa.matricula.casefold() == consulta:
                return pessoa
        return None
