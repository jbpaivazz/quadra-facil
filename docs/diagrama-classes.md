# Diagrama de classes final

O diagrama representa o módulo Python de cadastro de pessoas entregue no projeto. O protótipo web de agendamento de quadras continua sendo demonstrativo e ainda não grava reservas.

```mermaid
classDiagram
    class Pessoa {
        <<abstract>>
        -int id
        -str nome
        -int idade
        -float altura
        +SeApresentar()* str
    }
    class Aluno {
        -str matricula
        +SeApresentar() str
    }
    class Professor {
        -str disciplina
        +SeApresentar() str
    }
    class Coordenador {
        -str setor
        +SeApresentar() str
    }
    class SistemaCadastro {
        -PessoaDAO dao
        +cadastrarPessoa(Pessoa) int
        +Listar() list
        +buscarPorId(int) Pessoa
        +buscarPorNome(str) list
        +buscarPorMatricula(str) Aluno
        +atualizarPessoa(int, Pessoa) bool
        +removerPessoa(int) bool
    }
    class PessoaDAO {
        +inserir(Pessoa) int
        +listarTodos() list
        +buscarPorId(int) Pessoa
        +buscarPorNome(str) list
        +buscarPorMatricula(str) Aluno
        +atualizar(int, Pessoa) bool
        +remover(int) bool
    }
    class SQLite {
        <<database>>
        pessoa
        aluno
        professor
        coordenador
    }

    Pessoa <|-- Aluno
    Pessoa <|-- Professor
    Pessoa <|-- Coordenador
    SistemaCadastro --> PessoaDAO : delega operações
    PessoaDAO --> SQLite : lê e grava
    SQLite "1" --> "0..1" Aluno : pessoa_id
    SQLite "1" --> "0..1" Professor : pessoa_id
    SQLite "1" --> "0..1" Coordenador : pessoa_id
```

## Decisões do modelo

- `Pessoa` é abstrata. Seus atributos são privados e acessados por propriedades.
- `Aluno`, `Professor` e `Coordenador` chamam `super().__init__()` e sobrescrevem `SeApresentar()`.
- `SistemaCadastro` encaminha as operações ao `PessoaDAO`, que concentra o CRUD.
- A tabela `pessoa` armazena os dados comuns. Cada tabela de subtipo usa `pessoa_id` como chave primária e estrangeira.
- A matrícula é única. A exclusão da pessoa remove também o registro de subtipo por `ON DELETE CASCADE`.

## Arquivos relacionados

- Modelo Python: `src/pessoa.py`, `src/aluno.py`, `src/professor.py` e `src/coordenador.py`.
- Persistência: `dao/pessoa_dao.py` e `database/conexao.py`.
- Esquema: `database/schema.sql`.
