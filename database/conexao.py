"""Conexão e inicialização do SQLite com tratamento de falhas."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator


PASTA_DATABASE = Path(__file__).resolve().parent
ARQUIVO_BANCO = PASTA_DATABASE / "quadra_facil.sqlite3"
ARQUIVO_SCHEMA = PASTA_DATABASE / "schema.sql"


class ErroBancoDados(RuntimeError):
    """Erro de acesso ou persistência no banco."""


@contextmanager
def conectar() -> Iterator[sqlite3.Connection]:
    conexao = None
    try:
        PASTA_DATABASE.mkdir(parents=True, exist_ok=True)
        conexao = sqlite3.connect(ARQUIVO_BANCO)
        conexao.row_factory = sqlite3.Row
        conexao.execute("PRAGMA foreign_keys = ON")
        yield conexao
        conexao.commit()
    except sqlite3.Error as erro:
        if conexao is not None:
            conexao.rollback()
        raise ErroBancoDados(f"Falha ao acessar o banco de dados: {erro}") from erro
    finally:
        if conexao is not None:
            conexao.close()


def inicializar_banco() -> None:
    try:
        script = ARQUIVO_SCHEMA.read_text(encoding="utf-8")
        with conectar() as conexao:
            conexao.executescript(script)
    except OSError as erro:
        raise ErroBancoDados(f"Não foi possível ler o esquema do banco: {erro}") from erro
