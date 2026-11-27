PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS pessoa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER NOT NULL CHECK (idade >= 0),
    altura REAL NOT NULL CHECK (altura > 0),
    tipo TEXT NOT NULL CHECK (tipo IN ('Aluno', 'Professor', 'Coordenador'))
);

CREATE TABLE IF NOT EXISTS aluno (
    pessoa_id INTEGER PRIMARY KEY,
    matricula TEXT NOT NULL UNIQUE,
    FOREIGN KEY (pessoa_id) REFERENCES pessoa(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS professor (
    pessoa_id INTEGER PRIMARY KEY,
    disciplina TEXT NOT NULL,
    FOREIGN KEY (pessoa_id) REFERENCES pessoa(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS coordenador (
    pessoa_id INTEGER PRIMARY KEY,
    setor TEXT NOT NULL,
    FOREIGN KEY (pessoa_id) REFERENCES pessoa(id) ON DELETE CASCADE
);
