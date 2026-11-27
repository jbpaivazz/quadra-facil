"""Fachada do sistema; as operações são delegadas ao DAO do SQLite."""

from dao.pessoa_dao import PessoaDAO
from database.conexao import inicializar_banco
from src.aluno import Aluno
from src.pessoa import Pessoa


class SistemaCadastro:
    def __init__(self, dao: PessoaDAO | None = None) -> None:
        inicializar_banco()
        self.__dao = dao or PessoaDAO()

    def cadastrarPessoa(self, pessoa: Pessoa) -> int:
        if not isinstance(pessoa, Pessoa):
            raise TypeError("O cadastro aceita somente objetos do tipo Pessoa.")
        return self.__dao.inserir(pessoa)

    def Listar(self) -> list[Pessoa]:
        return self.__dao.listarTodos()

    def buscarPorNome(self, nome: str) -> list[Pessoa]:
        return self.__dao.buscarPorNome(nome)

    def buscarPorId(self, pessoa_id: int) -> Pessoa | None:
        return self.__dao.buscarPorId(pessoa_id)

    def buscarPorMatricula(self, matricula: str) -> Aluno | None:
        return self.__dao.buscarPorMatricula(matricula)

    def atualizarPessoa(self, pessoa_id: int, pessoa: Pessoa) -> bool:
        return self.__dao.atualizar(pessoa_id, pessoa)

    def removerPessoa(self, pessoa_id: int) -> bool:
        return self.__dao.remover(pessoa_id)
