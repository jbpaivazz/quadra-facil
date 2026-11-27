"""Operações CRUD para pessoas e seus dados específicos."""

import sqlite3

from database.conexao import ErroBancoDados, conectar
from src.aluno import Aluno
from src.coordenador import Coordenador
from src.pessoa import Pessoa
from src.professor import Professor


class PessoaDAO:
    """DAO que persiste pessoas e subclasses em tabelas relacionadas."""

    _CONSULTA_BASE = """
        SELECT p.id, p.nome, p.idade, p.altura, p.tipo,
               a.matricula, pr.disciplina, c.setor
        FROM pessoa p
        LEFT JOIN aluno a ON a.pessoa_id = p.id
        LEFT JOIN professor pr ON pr.pessoa_id = p.id
        LEFT JOIN coordenador c ON c.pessoa_id = p.id
    """

    @staticmethod
    def _converter(linha: sqlite3.Row) -> Pessoa:
        dados = {
            "nome": linha["nome"],
            "idade": linha["idade"],
            "altura": linha["altura"],
            "id": linha["id"],
        }
        if linha["tipo"] == "Aluno":
            return Aluno(**dados, matricula=linha["matricula"])
        if linha["tipo"] == "Professor":
            return Professor(**dados, disciplina=linha["disciplina"])
        if linha["tipo"] == "Coordenador":
            return Coordenador(**dados, setor=linha["setor"])
        raise ErroBancoDados(f"Tipo de pessoa desconhecido no banco: {linha['tipo']}")

    @staticmethod
    def _dados_especificos(pessoa: Pessoa) -> tuple[str, str, str]:
        if isinstance(pessoa, Aluno):
            return "Aluno", "aluno", pessoa.matricula
        if isinstance(pessoa, Professor):
            return "Professor", "professor", pessoa.disciplina
        if isinstance(pessoa, Coordenador):
            return "Coordenador", "coordenador", pessoa.setor
        raise TypeError("Tipo de pessoa não suportado pelo cadastro.")

    def inserir(self, pessoa: Pessoa) -> int:
        tipo, tabela, valor = self._dados_especificos(pessoa)
        coluna = {"aluno": "matricula", "professor": "disciplina", "coordenador": "setor"}[tabela]
        try:
            with conectar() as conexao:
                cursor = conexao.execute(
                    "INSERT INTO pessoa (nome, idade, altura, tipo) VALUES (?, ?, ?, ?)",
                    (pessoa.nome, pessoa.idade, pessoa.altura, tipo),
                )
                pessoa_id = cursor.lastrowid
                conexao.execute(
                    f"INSERT INTO {tabela} (pessoa_id, {coluna}) VALUES (?, ?)",
                    (pessoa_id, valor),
                )
                return pessoa_id
        except sqlite3.IntegrityError as erro:
            raise ValueError(f"Não foi possível inserir o cadastro: {erro}") from erro

    def listarTodos(self) -> list[Pessoa]:
        try:
            with conectar() as conexao:
                linhas = conexao.execute(self._CONSULTA_BASE + " ORDER BY p.id").fetchall()
                return [self._converter(linha) for linha in linhas]
        except sqlite3.Error as erro:
            raise ErroBancoDados(f"Falha ao listar pessoas: {erro}") from erro

    def buscarPorId(self, pessoa_id: int) -> Pessoa | None:
        try:
            with conectar() as conexao:
                linha = conexao.execute(
                    self._CONSULTA_BASE + " WHERE p.id = ?", (pessoa_id,)
                ).fetchone()
                return self._converter(linha) if linha else None
        except sqlite3.Error as erro:
            raise ErroBancoDados(f"Falha ao buscar pessoa por ID: {erro}") from erro

    def buscarPorNome(self, nome: str) -> list[Pessoa]:
        try:
            with conectar() as conexao:
                linhas = conexao.execute(
                    self._CONSULTA_BASE + " WHERE LOWER(p.nome) LIKE LOWER(?) ORDER BY p.nome",
                    (f"%{nome.strip()}%",),
                ).fetchall()
                return [self._converter(linha) for linha in linhas]
        except sqlite3.Error as erro:
            raise ErroBancoDados(f"Falha ao buscar pessoa por nome: {erro}") from erro

    def buscarPorMatricula(self, matricula: str) -> Aluno | None:
        try:
            with conectar() as conexao:
                linha = conexao.execute(
                    self._CONSULTA_BASE + " WHERE a.matricula = ?",
                    (matricula.strip(),),
                ).fetchone()
                return self._converter(linha) if linha else None
        except sqlite3.Error as erro:
            raise ErroBancoDados(f"Falha ao buscar aluno por matrícula: {erro}") from erro

    def atualizar(self, pessoa_id: int, pessoa: Pessoa) -> bool:
        tipo, tabela, valor = self._dados_especificos(pessoa)
        coluna = {"aluno": "matricula", "professor": "disciplina", "coordenador": "setor"}[tabela]
        try:
            with conectar() as conexao:
                atual = conexao.execute(
                    "SELECT tipo FROM pessoa WHERE id = ?", (pessoa_id,)
                ).fetchone()
                if atual is None:
                    return False
                if atual["tipo"] != tipo:
                    raise ValueError("O registro deve manter o mesmo tipo de pessoa.")
                conexao.execute(
                    "UPDATE pessoa SET nome = ?, idade = ?, altura = ? WHERE id = ?",
                    (pessoa.nome, pessoa.idade, pessoa.altura, pessoa_id),
                )
                conexao.execute(
                    f"UPDATE {tabela} SET {coluna} = ? WHERE pessoa_id = ?",
                    (valor, pessoa_id),
                )
                return True
        except sqlite3.IntegrityError as erro:
            raise ValueError(f"Não foi possível atualizar o cadastro: {erro}") from erro

    def remover(self, pessoa_id: int) -> bool:
        try:
            with conectar() as conexao:
                cursor = conexao.execute("DELETE FROM pessoa WHERE id = ?", (pessoa_id,))
                return cursor.rowcount > 0
        except sqlite3.Error as erro:
            raise ErroBancoDados(f"Falha ao remover pessoa: {erro}") from erro
