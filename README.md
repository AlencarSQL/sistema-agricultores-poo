# Sistema de Apoio a Pequenos Agricultores (POO + Banco de Dados)

Aplicacao desenvolvida em **Python** aplicando os quatro pilares da **Programacao Orientada a Objetos** (Abstracao, Encapsulamento, Heranca e Polimorfismo) com persistencia relacional em SQL.

## Como Executar
```bash
python main.py
```
Por padrao, o sistema cria automaticamente o banco local `agricultores.db` (SQLite) com dados de demonstracao. Para conectar ao PostgreSQL, defina a variavel de ambiente `DATABASE_URL` e execute `database/schema.sql`.

## Estrutura do Repositorio
- `models/`: Entidades de dominio (`Usuario`, `Produtor`, `Comprador`, `Produto`, `PontoVenda`, `Pedido`, `MetodoPagamento`).
- `repositories/`: Camada de acesso a dados em SQL puro.
- `services/`: Regras de negocio e orquestracao transacional.
- `database/`: Script DDL (`schema.sql`) e gerenciador de conexao (`connection.py`).
- `docs/`: Documentacao tecnica (`prd.md`, `arquitetura.md`, `skills.md` e `specs/`).
