from database.connection import DatabaseConnection
from models.produto import Produto


class ProdutoRepository:
    def __init__(self, db: DatabaseConnection):
        self.db = db

    def salvar(self, produto: Produto) -> Produto:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO produto (id_produtor, nome, categoria, descricao, preco,
                                 unidade_venda, quantidade_disponivel, sem_agrotoxico,
                                 direto_da_roca, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            produto.id_produtor, produto.nome, produto.categoria, produto.descricao,
            produto.preco, produto.unidade_venda, produto.quantidade_disponivel,
            int(produto.sem_agrotoxico), int(produto.direto_da_roca), produto.status
        ))
        produto.id_produto = cursor.lastrowid
        conn.commit()
        conn.close()
        return produto

    def listar_por_produtor(self, id_produtor: int) -> list[Produto]:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produto WHERE id_produtor = ? ORDER BY nome ASC", (id_produtor,))
        rows = cursor.fetchall()
        conn.close()
        return [self._map_row(r) for r in rows]

    def pesquisar_disponiveis(self, termo: str = "", sem_agrotoxico: bool = False) -> list[dict]:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        query = """
            SELECT p.*, u.nome_exibicao, u.bairros_venda, u.numero_registro, u.nome_cooperativa
            FROM produto p
            JOIN usuario u ON u.id_usuario = p.id_produtor
            WHERE p.status = 1 AND p.quantidade_disponivel > 0 AND u.status = 1
              AND LOWER(p.nome) LIKE ?
        """
        params = [f"%{termo.lower()}%"]
        if sem_agrotoxico:
            query += " AND p.sem_agrotoxico = 1"
        query += " ORDER BY p.nome ASC"
        cursor.execute(query, params)
        rows = [dict(r) for r in cursor.fetchall()]
        conn.close()
        return rows

    def buscar_por_id(self, id_produto: int) -> Produto | None:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produto WHERE id_produto = ?", (id_produto,))
        row = cursor.fetchone()
        conn.close()
        return self._map_row(row) if row else None

    def atualizar_estoque(self, produto: Produto):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE produto SET quantidade_disponivel = ?, status = ?
            WHERE id_produto = ?
        """, (produto.quantidade_disponivel, produto.status, produto.id_produto))
        conn.commit()
        conn.close()

    @staticmethod
    def _map_row(row) -> Produto:
        return Produto(
            id_produto=row["id_produto"],
            id_produtor=row["id_produtor"],
            nome=row["nome"],
            categoria=row["categoria"],
            descricao=row["descricao"],
            preco=row["preco"],
            unidade_venda=row["unidade_venda"],
            quantidade_disponivel=row["quantidade_disponivel"],
            sem_agrotoxico=bool(row["sem_agrotoxico"]),
            direto_da_roca=bool(row["direto_da_roca"]),
            status=row["status"]
        )
