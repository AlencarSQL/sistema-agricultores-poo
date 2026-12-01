class Produto:
    """Entidade Produto com encapsulamento de preco e estoque (RF006, RF007, RF008)."""

    def __init__(self, id_produtor: int, nome: str, categoria: str, preco: float,
                 unidade_venda: str, quantidade_disponivel: float,
                 descricao: str = "", sem_agrotoxico: bool = False,
                 direto_da_roca: bool = False, status: int = 1, id_produto: int = None):
        self.id_produto = id_produto
        self.id_produtor = id_produtor
        self.nome = nome
        self.categoria = categoria
        self.descricao = descricao
        self.__preco = 0.0
        self.preco = preco
        self.unidade_venda = unidade_venda
        self.__quantidade_disponivel = 0.0
        self.quantidade_disponivel = quantidade_disponivel
        self.sem_agrotoxico = sem_agrotoxico
        self.direto_da_roca = direto_da_roca
        self.status = status

    @property
    def preco(self) -> float:
        return self.__preco

    @preco.setter
    def preco(self, valor: float):
        if valor <= 0:
            raise ValueError("O preco deve ser maior que zero (RF006).")
        self.__preco = round(float(valor), 2)

    @property
    def quantidade_disponivel(self) -> float:
        return self.__quantidade_disponivel

    @quantidade_disponivel.setter
    def quantidade_disponivel(self, valor: float):
        if valor < 0:
            raise ValueError("A quantidade em estoque nao pode ser negativa (RF008).")
        self.__quantidade_disponivel = round(float(valor), 3)
        if self.__quantidade_disponivel == 0:
            self.status = 3

    def baixar_estoque(self, quantidade: float):
        if quantidade > self.__quantidade_disponivel:
            raise ValueError("Quantidade solicitada maior que a disponivel em estoque.")
        self.quantidade_disponivel = self.__quantidade_disponivel - quantidade

    def selos_formatados(self) -> str:
        selos = []
        if self.sem_agrotoxico:
            selos.append("Sem agrotoxico (informado pelo produtor)")
        if self.direto_da_roca:
            selos.append("Direto da roca (informado pelo produtor)")
        return " | ".join(selos) if selos else "Sem selos adicionais"
