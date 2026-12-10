# Roteiro da apresentação final

Tempo total previsto: 13 a 15 minutos. O grupo pode dividir as falas por seção.

## Apresentação técnica, 5 minutos

1. **Abertura, 20 s.** Apresente o Quadra Fácil e diga que esta entrega demonstra o módulo Python de cadastro usado na atividade de POO. O protótipo web de quadras ainda usa dados demonstrativos.
2. **Arquitetura, 1 min.** Mostre o fluxo `main.py` → `SistemaCadastro` → `PessoaDAO` → SQLite. O menu recebe entradas e o sistema delega o acesso persistente ao DAO.
3. **UML e POO, 1 min 40 s.** Explique `Pessoa` abstrata, o encapsulamento dos campos e a herança de `Aluno`, `Professor` e `Coordenador`. Cada subtipo chama `super().__init__()` e define seu próprio `SeApresentar()`.
4. **Banco e DAO, 1 min 40 s.** Mostre as tabelas do esquema e explique que os dados comuns ficam em `pessoa`; os dados específicos ficam na tabela relacionada de cada subtipo. O DAO oferece inserir, listar, buscar, atualizar e remover.
5. **Transição para a demonstração, 20 s.** Explique que o próximo passo será cadastrar um aluno, fechar o programa e consultar a mesma matrícula após iniciar outra execução.

## Demonstração prática, 5 minutos

Abra o terminal na pasta do projeto e execute:

```bash
python main.py
```

1. Escolha `1` para cadastrar e depois `1` para o tipo Aluno.
2. Use um nome de demonstração, idade, altura e uma matrícula fácil de reconhecer, por exemplo `DEMO-2026`.
3. Escolha `2` para listar e destaque o ID gerado.
4. Escolha `0` para encerrar o processo.
5. Execute `python main.py` novamente e escolha `4`. Digite a matrícula usada. O programa deve localizar o mesmo cadastro no SQLite.
6. Se houver tempo, mostre edição (opção `5`) e remoção (opção `6`) pelo ID. Para uma demonstração curta, esses passos podem ser apenas explicados.

O arquivo `database/quadra_facil.sqlite3` é criado na primeira execução e fica ignorado pelo Git. O esquema versionado está em `database/schema.sql`.

## Arguição técnica, 3 a 5 minutos

### Por que usar DAO?

O DAO concentra SQL e conversão entre linhas do SQLite e objetos Python. O restante do sistema chama métodos de cadastro sem montar consultas SQL no menu.

### Como o sistema demonstra polimorfismo?

O menu chama `SeApresentar()` no objeto. Python executa a versão correspondente ao tipo real do objeto, como `Aluno` ou `Professor`.

### Como os dados sobrevivem ao encerramento?

O DAO grava os registros no arquivo SQLite `database/quadra_facil.sqlite3`. Uma nova execução abre o mesmo arquivo e consulta os dados persistidos.

### Como as subclasses se relacionam às tabelas?

Cada registro comum tem um ID em `pessoa`. A tabela específica usa esse ID como chave estrangeira. Em `aluno`, a matrícula também tem restrição `UNIQUE`.

### O que acontece quando uma pessoa é removida?

O DAO apaga o registro de `pessoa`. A chave estrangeira com `ON DELETE CASCADE` apaga o registro correspondente da tabela de subtipo.

### O agendamento de quadras já usa esse banco?

Ainda não. O protótipo web continua demonstrativo. A camada SQLite desta entrega persiste o módulo Python de pessoas exigido na atividade.

## Antes de apresentar

- Faça um cadastro de demonstração e confirme que ele aparece depois de reiniciar o programa.
- Use uma matrícula de demonstração inédita ou remova o cadastro depois da apresentação.
- Abra `docs/diagrama-classes.md` para consultar o UML final.
- Inicie o terminal na pasta raiz `quadra-facil`, onde está `main.py`.
