"""Representação de um professor."""

from src.pessoa import Pessoa


class Professor(Pessoa):
    def __init__(self, nome: str, idade: int, altura: float, disciplina: str, *, id: int | None = None) -> None:
        super().__init__(nome, idade, altura, id=id)
        self.disciplina = disciplina

    @property
    def disciplina(self) -> str:
        return self.__disciplina

    @disciplina.setter
    def disciplina(self, valor: str) -> None:
        valor = valor.strip()
        if not valor:
            raise ValueError("A disciplina não pode ficar vazia.")
        self.__disciplina = valor

    def SeApresentar(self) -> str:
        return (
            f"Professor(a): {self.nome} | Idade: {self.idade} | Altura: {self.altura:.2f} m"
            f" | Disciplina: {self.disciplina}"
        )
