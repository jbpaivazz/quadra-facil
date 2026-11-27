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
- `src/sistema_cadastro.py`: coleção dinâmica, listagem e buscas.
- `src/main.py`: menu interativo de terminal.
- `main.py`: ponto de entrada do programa Python.

## Cadastro de pessoas em Python

O modelo usa `Pessoa` como classe abstrata, com atributos encapsulados, e as subclasses `Aluno`, `Professor` e `Coordenador`. Cada subclasse reutiliza o construtor da classe base com `super().__init__()` e sobrescreve `SeApresentar()`.

Para executar o menu interativo a partir da pasta do projeto, use Python 3.10 ou superior:

```bash
python main.py
```

O cadastro fica em memória enquanto o programa está aberto. O menu permite cadastrar, listar e buscar pessoas por nome ou matrícula.

## Próximos passos

1. Definir tecnologia de backend e banco de dados.
2. Implementar autenticação e perfis de usuário/administrador.
3. Persistir quadras, disponibilidade e reservas.
4. Validar regras de conflito no servidor.

## Requisitos do projeto

Consulte [docs/requisitos.md](docs/requisitos.md) para o escopo inicial de usuários, reservas e administração.

## Contribuição

Este repositório é mantido individualmente. Use sua conta GitHub e identidade Git próprias para registrar as alterações.
