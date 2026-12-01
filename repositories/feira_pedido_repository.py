from database.connection import DatabaseConnection
from models.ponto_venda import PontoVenda
from models.pedido import Pedido


class FeiraPedidoRepository:
    def __init__(self, db: DatabaseConnection):
        self.db = db

    def salvar_ponto_venda(self, ponto: PontoVenda) -> PontoVenda:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO ponto_venda (id_produtor, local_venda, bairro, municipio,
                                     data_venda, horario_inicio, horario_fim, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ponto.id_produtor, ponto.local_venda, ponto.bairro, ponto.municipio,
            ponto.data_venda, ponto.horario_inicio, ponto.horario_fim, ponto.status
        ))
        ponto.id_ponto = cursor.lastrowid
        conn.commit()
        conn.close()
        return ponto

    def listar_feiras_ativas(self, bairro: str = "") -> list[dict]:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        query = """
            SELECT pv.*, u.nome_exibicao
            FROM ponto_venda pv
            JOIN usuario u ON u.id_usuario = pv.id_produtor
            WHERE pv.status = 1 AND LOWER(pv.bairro) LIKE ?
            ORDER BY pv.data_venda ASC, pv.horario_inicio ASC
        """
        cursor.execute(query, (f"%{bairro.lower()}%",))
        rows = [dict(r) for r in cursor.fetchall()]
        conn.close()
        return rows

    def salvar_pedido(self, pedido: Pedido) -> Pedido:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO pedido (numero_pedido, id_comprador, id_produtor,
                                forma_recebimento, forma_pagamento, valor_total, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            pedido.numero_pedido, pedido.id_comprador, pedido.id_produtor,
            pedido.forma_recebimento, pedido.forma_pagamento, pedido.valor_total, pedido.status
        ))
        pedido.id_pedido = cursor.lastrowid
        for item in pedido.itens:
            cursor.execute("""
                INSERT INTO item_pedido (id_pedido, id_produto, quantidade, valor_unitario)
                VALUES (?, ?, ?, ?)
            """, (pedido.id_pedido, item.id_produto, item.quantidade, item.valor_unitario))
        conn.commit()
        conn.close()
        return pedido

    def atualizar_status_pedido(self, id_pedido: int, novo_status: int):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE pedido SET status = ? WHERE id_pedido = ?", (novo_status, id_pedido))
        conn.commit()
        conn.close()

    def listar_pedidos_usuario(self, id_usuario: int, tipo_perfil: str) -> list[dict]:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        coluna = "id_produtor" if tipo_perfil == "PRODUTOR" else "id_comprador"
        cursor.execute(f"SELECT * FROM pedido WHERE {coluna} = ? ORDER BY id_pedido DESC", (id_usuario,))
        rows = [dict(r) for r in cursor.fetchall()]
        conn.close()
        return rows
