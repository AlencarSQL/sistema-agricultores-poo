# Spec 03 - Fluxo de Pedidos, Feiras e Pagamentos
- **Requisitos:** RF009, RF013, RF015, RF016, RF017, RF018.
- **Classes:** `PontoVenda`, `Pedido`, `ItemPedido`, `MetodoPagamento`, `PagamentoPix`, `PagamentoCartao`.
- **Regras:**
  - Cada pedido vincula um comprador a um unico produtor.
  - O pagamento e processado polimorficamente via `MetodoPagamento.processar(valor)` e, sendo aprovado, aciona a baixa automatica do estoque do produto.
