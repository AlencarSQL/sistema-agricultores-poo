# Arquitetura do Sistema

## 1. Padrao Arquitetural
O projeto adota uma **Arquitetura em Camadas (Layered Architecture)** orientada a objetos para separar responsabilidades de apresentacao, dominio, regras de negocio e persistencia:

1. **Camada de Apresentacao (`main.py`):** Interface interativa CLI responsavel pela entrada/saida de dados e roteamento polimorfico entre perfis.
2. **Camada de Servico (`services/sistema_service.py`):** Coordena casos de uso, validacoes de estoque, geracao de pedidos e processamento de pagamento.
3. **Camada de Dominio (`models/`):** Concentra as entidades e os **4 Pilares de POO**:
   - **Abstracao:** `Usuario(ABC)` e `MetodoPagamento(ABC)`.
   - **Heranca:** `Produtor(Usuario)` e `Comprador(Usuario)`.
   - **Encapsulamento:** Atributos privados (`__cpf`, `__senha_hash`, `__preco`, `__quantidade_disponivel`) com `@property` e setters validados.
   - **Polimorfismo:** `exibir_painel()` nos perfis de usuario e `processar()` em `PagamentoPix` e `PagamentoCartao`.
4. **Camada de Persistencia (`repositories/` e `database/`):** Execucao de comandos SQL parametrizados (`INSERT`, `SELECT`, `UPDATE`, `JOIN`) mantendo integridade referencial, de entidade, dominio e unicidade.
