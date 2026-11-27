"""Representação de um aluno."""

from src.pessoa import Pessoa


class Aluno(Pessoa):
    def __init__(self, nome: str, idade: int, altura: float, matricula: str, *, id: int | None = None) -> None:
        super().__init__(nome, idade, altura, id=id)
        self.matricula = matricula

    @property
    def matricula(self) -> str:
        return self.__matricula

    @matricula.setter
    def matricula(self, valor: str) -> None:
        valor = valor.strip()
        if not valor:
            raise ValueError("A matrícula não pode ficar vazia.")
        self.__matricula = valor

    def SeApresentar(self) -> str:
        return (
            f"Aluno: {self.nome} | Idade: {self.idade} | Altura: {self.altura:.2f} m"
            f" | Matrícula: {self.matricula}"
        )
