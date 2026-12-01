from abc import ABC, abstractmethod
import uuid


class MetodoPagamento(ABC):
    """
    ABSTRACAO + POLIMORFISMO (RF016):
    Interface para processamento de pagamentos sem armazenar dados sensiveis de cartao (RNF09).
    """

    @abstractmethod
    def processar(self, valor: float) -> dict:
        pass


class PagamentoPix(MetodoPagamento):
    def processar(self, valor: float) -> dict:
        tx_id = f"PIX-{uuid.uuid4().hex[:10].upper()}"
        return {
            "forma": "PIX",
            "status": "APROVADO",
            "id_transacao": tx_id,
            "valor": valor,
            "detalhe": f"QR Code Copia e Cola validado pelo gateway ({tx_id})"
        }


class PagamentoCartao(MetodoPagamento):
    def __init__(self, modalidade: str = "CREDITO"):
        self.modalidade = modalidade

    def processar(self, valor: float) -> dict:
        tx_id = f"CARD-{uuid.uuid4().hex[:10].upper()}"
        return {
            "forma": f"CARTAO_{self.modalidade}",
            "status": "APROVADO",
            "id_transacao": tx_id,
            "valor": valor,
            "detalhe": f"Autorizado via gateway externo sem persistencia de PAN ({tx_id})"
        }
