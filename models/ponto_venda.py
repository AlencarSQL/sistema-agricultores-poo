class PontoVenda:
    """Entidade Ponto de Venda / Feira divulgada pelo produtor (RF009)."""

    def __init__(self, id_produtor: int, local_venda: str, bairro: str,
                 municipio: str, data_venda: str, horario_inicio: str,
                 horario_fim: str, status: int = 1, id_ponto: int = None):
        if horario_fim <= horario_inicio:
            raise ValueError("O horario final deve ser maior que o inicial (RF009).")
        self.id_ponto = id_ponto
        self.id_produtor = id_produtor
        self.local_venda = local_venda
        self.bairro = bairro
        self.municipio = municipio
        self.data_venda = data_venda
        self.horario_inicio = horario_inicio
        self.horario_fim = horario_fim
        self.status = status
