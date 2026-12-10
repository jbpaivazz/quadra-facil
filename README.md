# Quadra Fácil

Sistema de agendamento de quadras esportivas em Santa Inês e região.

## Objetivo

Facilitar a consulta de disponibilidade e a reserva de quadras, reduzindo conflitos de horários e organizando a gestão de reservas para usuários e administradores.

## Escopo inicial

- Consultar quadras e horários disponíveis.
- Selecionar um horário e solicitar uma reserva.
- Acompanhar os próprios agendamentos.
- Administrador cadastra quadras e gerencia reservas.

## Protótipo

A versão inicial é uma interface estática para validar o fluxo de consulta e reserva. Os dados são demonstrativos e ainda não são persistidos.

Abra `index.html` no navegador para visualizar.

## Estrutura

- `index.html`: estrutura da página.
- `src/styles.css`: estilos responsivos.
- `src/app.js`: interação de filtros e formulário de reserva.
- `src/pessoa.py`, `src/aluno.py`, `src/professor.py` e `src/coordenador.py`: modelo orientado a objetos em Python.
- `src/sistema_cadastro.py`: interface do sistema, delegando persistência ao DAO.
- `src/main.py`: menu interativo de terminal.
- `main.py`: ponto de entrada do programa Python.
- `database/schema.sql` e `database/conexao.py`: esquema e conexão SQLite.
- `dao/pessoa_dao.py`: operações de persistência CRUD.

## Cadastro de pessoas em Python

O modelo usa `Pessoa` como classe abstrata, com atributos encapsulados, e as subclasses `Aluno`, `Professor` e `Coordenador`. Cada subclasse reutiliza o construtor da classe base com `super().__init__()` e sobrescreve `SeApresentar()`. O `SistemaCadastro` delega as operações ao `PessoaDAO`; os dados são gravados em SQLite e permanecem salvos entre execuções.

Para executar o menu interativo a partir da pasta do projeto, use Python 3.10 ou superior:

```bash
python main.py
```

O menu permite cadastrar, listar, buscar por nome ou matrícula, atualizar e remover por ID. O banco é criado automaticamente em `database/quadra_facil.sqlite3` conforme o esquema em `database/schema.sql`.

## Documentação da entrega final

- [Diagrama UML das classes](docs/diagrama-classes.md)
- [Roteiro da apresentação, demo e arguição](docs/roteiro-apresentacao.md)
- [Slides da apresentação final](docs/apresentacao-final.pptx)

O módulo SQLite persiste os cadastros de pessoas da atividade prática. O agendamento web de quadras continua como protótipo com dados demonstrativos. Próximos passos do produto incluem autenticação e persistência de quadras, horários e reservas.

## Requisitos do projeto

Consulte [docs/requisitos.md](docs/requisitos.md) para o escopo inicial de usuários, reservas e administração.

## Contribuição

Este repositório é mantido individualmente. Use sua conta GitHub e identidade Git próprias para registrar as alterações.
