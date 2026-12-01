class ItemPedido:
    def __init__(self, id_produto: int, nome_produto: str, quantidade: float, valor_unitario: float):
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser maior que zero.")
        self.id_produto = id_produto
        self.nome_produto = nome_produto
        self.quantidade = quantidade
        self.valor_unitario = valor_unitario

    @property
    def subtotal(self) -> float:
        return round(self.quantidade * self.valor_unitario, 2)


class Pedido:
    """Entidade Pedido vinculando um comprador a um unico produtor (RF015)."""

    STATUS_MAP = {
        0: "Aguardando Pagamento",
        1: "Pago",
        2: "Aceito pelo Produtor",
        3: "Recusado",
        4: "Entregue/Retirado",
        5: "Cancelado",
        6: "Expirado"
    }

    def __init__(self, numero_pedido: str, id_comprador: int, id_produtor: int,
                 forma_recebimento: str, forma_pagamento: str,
                 itens: list[ItemPedido], status: int = 0, id_pedido: int = None):
        self.id_pedido = id_pedido
        self.numero_pedido = numero_pedido
        self.id_comprador = id_comprador
        self.id_produtor = id_produtor
        self.forma_recebimento = forma_recebimento
        self.forma_pagamento = forma_pagamento
        self.itens = itens
        self.status = status

    @property
    def valor_total(self) -> float:
        return round(sum(item.subtotal for item in self.itens), 2)
