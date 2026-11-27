"""Classe abstrata que representa uma pessoa cadastrada."""

from abc import ABC, abstractmethod


class Pessoa(ABC):
    """Superclasse com dados privados e apresentação polimórfica."""

    def __init__(self, nome: str, idade: int, altura: float, *, id: int | None = None) -> None:
        self.__id = id
        self.nome = nome
        self.idade = idade
        self.altura = altura

    @property
    def id(self) -> int | None:
        return self.__id

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, valor: str) -> None:
        valor = valor.strip()
        if not valor:
            raise ValueError("O nome não pode ficar vazio.")
        self.__nome = valor

    @property
    def idade(self) -> int:
        return self.__idade

    @idade.setter
    def idade(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError("A idade deve ser um número inteiro maior ou igual a zero.")
        self.__idade = valor

    @property
    def altura(self) -> float:
        return self.__altura

    @altura.setter
    def altura(self, valor: float) -> None:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("A altura deve ser maior que zero.")
        self.__altura = float(valor)

    @abstractmethod
    def SeApresentar(self) -> str:
        """Retorna uma apresentação específica da subclasse."""
        raise NotImplementedError
