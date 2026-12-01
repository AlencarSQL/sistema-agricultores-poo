# Spec 02 - Catalogo de Produtos e Controle de Estoque
- **Requisitos:** RF006, RF007, RF008, RF010, RF011.
- **Classes:** `Produto`, `ProdutoRepository`.
- **Regras:**
  - Preco deve ser estritamente maior que zero (`preco > 0`).
  - Quantidade disponivel nao pode ser negativa; ao atingir `0`, o status muda automaticamente para `3` (Esgotado).
  - A pesquisa retorna apenas produtos ativos (`status = 1`) com estoque disponivel.
