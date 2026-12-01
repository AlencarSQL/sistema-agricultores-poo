import os
import sqlite3

try:
    import psycopg2
except ImportError:
    psycopg2 = None


class DatabaseConnection:
    """Gerencia a conexao com PostgreSQL (ou SQLite local como fallback)."""

    def __init__(self):
        self.db_url = os.getenv("DATABASE_URL")

    def get_connection(self):
        if self.db_url and psycopg2:
            return psycopg2.connect(self.db_url)
        conn = sqlite3.connect("agricultores.db")
        conn.row_factory = sqlite3.Row
        return conn

    def initialize_schema(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        if isinstance(conn, sqlite3.Connection):
            cursor.executescript("""
                PRAGMA foreign_keys = ON;
                CREATE TABLE IF NOT EXISTS usuario (
                    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                    tipo_perfil TEXT NOT NULL CHECK (tipo_perfil IN ('PRODUTOR', 'COMPRADOR')),
                    cpf TEXT NOT NULL UNIQUE,
                    nome_completo TEXT NOT NULL,
                    telefone TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    senha_hash TEXT NOT NULL,
                    municipio TEXT NOT NULL,
                    status INTEGER NOT NULL DEFAULT 1,
                    nome_exibicao TEXT,
                    bairros_venda TEXT,
                    numero_registro TEXT,
                    nome_cooperativa TEXT,
                    bairro_residencia TEXT,
                    receber_avisos INTEGER DEFAULT 0
                );
                CREATE TABLE IF NOT EXISTS produto (
                    id_produto INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_produtor INTEGER NOT NULL REFERENCES usuario(id_usuario),
                    nome TEXT NOT NULL,
                    categoria TEXT NOT NULL,
                    descricao TEXT,
                    preco REAL NOT NULL CHECK (preco > 0),
                    unidade_venda TEXT NOT NULL,
                    quantidade_disponivel REAL NOT NULL CHECK (quantidade_disponivel >= 0),
                    sem_agrotoxico INTEGER NOT NULL DEFAULT 0,
                    direto_da_roca INTEGER NOT NULL DEFAULT 0,
                    status INTEGER NOT NULL DEFAULT 1,
                    UNIQUE (id_produtor, nome, unidade_venda)
                );
                CREATE TABLE IF NOT EXISTS ponto_venda (
                    id_ponto INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_produtor INTEGER NOT NULL REFERENCES usuario(id_usuario),
                    local_venda TEXT NOT NULL,
                    bairro TEXT NOT NULL,
                    municipio TEXT NOT NULL,
                    data_venda TEXT NOT NULL,
                    horario_inicio TEXT NOT NULL,
                    horario_fim TEXT NOT NULL,
                    status INTEGER NOT NULL DEFAULT 1
                );
                CREATE TABLE IF NOT EXISTS pedido (
                    id_pedido INTEGER PRIMARY KEY AUTOINCREMENT,
                    numero_pedido TEXT NOT NULL UNIQUE,
                    id_comprador INTEGER NOT NULL REFERENCES usuario(id_usuario),
                    id_produtor INTEGER NOT NULL REFERENCES usuario(id_usuario),
                    forma_recebimento TEXT NOT NULL,
                    forma_pagamento TEXT NOT NULL,
                    valor_total REAL NOT NULL CHECK (valor_total > 0),
                    status INTEGER NOT NULL DEFAULT 0,
                    data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
                CREATE TABLE IF NOT EXISTS item_pedido (
                    id_item INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_pedido INTEGER NOT NULL REFERENCES pedido(id_pedido),
                    id_produto INTEGER NOT NULL REFERENCES produto(id_produto),
                    quantidade REAL NOT NULL CHECK (quantidade > 0),
                    valor_unitario REAL NOT NULL CHECK (valor_unitario > 0)
                );
            """)
        else:
            with open("database/schema.sql", "r", encoding="utf-8") as f:
                cursor.execute(f.read())
        conn.commit()
        conn.close()
