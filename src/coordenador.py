"""Representação de um coordenador."""

from src.pessoa import Pessoa


class Coordenador(Pessoa):
    def __init__(self, nome: str, idade: int, altura: float, setor: str, *, id: int | None = None) -> None:
        super().__init__(nome, idade, altura, id=id)
        self.setor = setor

    @property
    def setor(self) -> str:
        return self.__setor

    @setor.setter
    def setor(self, valor: str) -> None:
        valor = valor.strip()
        if not valor:
            raise ValueError("O setor não pode ficar vazio.")
        self.__setor = valor

    def SeApresentar(self) -> str:
        return (
            f"Coordenador(a): {self.nome} | Idade: {self.idade} | Altura: {self.altura:.2f} m"
            f" | Setor: {self.setor}"
        )
