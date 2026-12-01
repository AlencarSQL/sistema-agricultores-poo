-- Script DDL - Sistema de Apoio a Pequenos Agricultores
-- Avaliacao Integrada POO / Banco de Dados

CREATE TABLE IF NOT EXISTS usuario (
    id_usuario SERIAL PRIMARY KEY,
    tipo_perfil VARCHAR(15) NOT NULL CHECK (tipo_perfil IN ('PRODUTOR', 'COMPRADOR')),
    cpf VARCHAR(14) NOT NULL UNIQUE,
    nome_completo VARCHAR(120) NOT NULL,
    telefone VARCHAR(15) NOT NULL,
    email VARCHAR(200) NOT NULL UNIQUE,
    senha_hash VARCHAR(255) NOT NULL,
    municipio VARCHAR(100) NOT NULL,
    status INTEGER NOT NULL DEFAULT 1 CHECK (status IN (0, 1, 2, 3)),
    nome_exibicao VARCHAR(80),
    bairros_venda TEXT,
    numero_registro VARCHAR(30),
    nome_cooperativa VARCHAR(100),
    bairro_residencia VARCHAR(100),
    receber_avisos BOOLEAN DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS produto (
    id_produto SERIAL PRIMARY KEY,
    id_produtor INTEGER NOT NULL REFERENCES usuario(id_usuario),
    nome VARCHAR(80) NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    descricao VARCHAR(200),
    preco NUMERIC(10, 2) NOT NULL CHECK (preco > 0),
    unidade_venda VARCHAR(20) NOT NULL,
    quantidade_disponivel NUMERIC(10, 3) NOT NULL CHECK (quantidade_disponivel >= 0),
    sem_agrotoxico BOOLEAN NOT NULL DEFAULT FALSE,
    direto_da_roca BOOLEAN NOT NULL DEFAULT FALSE,
    status INTEGER NOT NULL DEFAULT 1 CHECK (status IN (1, 2, 3, 4)),
    UNIQUE (id_produtor, nome, unidade_venda)
);

CREATE TABLE IF NOT EXISTS ponto_venda (
    id_ponto SERIAL PRIMARY KEY,
    id_produtor INTEGER NOT NULL REFERENCES usuario(id_usuario),
    local_venda VARCHAR(120) NOT NULL,
    bairro VARCHAR(100) NOT NULL,
    municipio VARCHAR(100) NOT NULL,
    data_venda VARCHAR(10) NOT NULL,
    horario_inicio VARCHAR(5) NOT NULL,
    horario_fim VARCHAR(5) NOT NULL,
    status INTEGER NOT NULL DEFAULT 1 CHECK (status IN (1, 2, 3))
);

CREATE TABLE IF NOT EXISTS pedido (
    id_pedido SERIAL PRIMARY KEY,
    numero_pedido VARCHAR(15) NOT NULL UNIQUE,
    id_comprador INTEGER NOT NULL REFERENCES usuario(id_usuario),
    id_produtor INTEGER NOT NULL REFERENCES usuario(id_usuario),
    forma_recebimento VARCHAR(20) NOT NULL,
    forma_pagamento VARCHAR(20) NOT NULL,
    valor_total NUMERIC(10, 2) NOT NULL CHECK (valor_total > 0),
    status INTEGER NOT NULL DEFAULT 0 CHECK (status IN (0, 1, 2, 3, 4, 5, 6)),
    data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS item_pedido (
    id_item SERIAL PRIMARY KEY,
    id_pedido INTEGER NOT NULL REFERENCES pedido(id_pedido),
    id_produto INTEGER NOT NULL REFERENCES produto(id_produto),
    quantidade NUMERIC(10, 3) NOT NULL CHECK (quantidade > 0),
    valor_unitario NUMERIC(10, 2) NOT NULL CHECK (valor_unitario > 0)
);
