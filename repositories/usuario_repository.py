from database.connection import DatabaseConnection
from models.usuario import Usuario, Produtor, Comprador


class UsuarioRepository:
    def __init__(self, db: DatabaseConnection):
        self.db = db

    def salvar(self, usuario: Usuario) -> Usuario:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        if isinstance(usuario, Produtor):
            cursor.execute("""
                INSERT INTO usuario (tipo_perfil, cpf, nome_completo, telefone, email,
                                     senha_hash, municipio, status, nome_exibicao,
                                     bairros_venda, numero_registro, nome_cooperativa)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                "PRODUTOR", usuario.cpf, usuario.nome_completo, usuario.telefone,
                usuario.email, usuario.senha_hash, usuario.municipio, usuario.status,
                usuario.nome_exibicao, usuario.bairros_venda, usuario.numero_registro,
                usuario.nome_cooperativa
            ))
        elif isinstance(usuario, Comprador):
            cursor.execute("""
                INSERT INTO usuario (tipo_perfil, cpf, nome_completo, telefone, email,
                                     senha_hash, municipio, status, bairro_residencia, receber_avisos)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                "COMPRADOR", usuario.cpf, usuario.nome_completo, usuario.telefone,
                usuario.email, usuario.senha_hash, usuario.municipio, usuario.status,
                usuario.bairro_residencia, int(usuario.receber_avisos)
            ))
        usuario.id_usuario = cursor.lastrowid
        conn.commit()
        conn.close()
        return usuario

    def buscar_por_login(self, login: str) -> Usuario | None:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuario WHERE email = ? OR cpf = ?", (login, login))
        row = cursor.fetchone()
        conn.close()
        if not row:
            return None
        if row["tipo_perfil"] == "PRODUTOR":
            return Produtor(
                id_usuario=row["id_usuario"],
                nome_completo=row["nome_completo"],
                cpf=row["cpf"],
                telefone=row["telefone"],
                email=row["email"],
                senha=row["senha_hash"],
                municipio=row["municipio"],
                bairros_venda=row["bairros_venda"],
                nome_exibicao=row["nome_exibicao"],
                numero_registro=row["numero_registro"],
                nome_cooperativa=row["nome_cooperativa"],
                status=row["status"],
                senha_ja_hash=True
            )
        return Comprador(
            id_usuario=row["id_usuario"],
            nome_completo=row["nome_completo"],
            cpf=row["cpf"],
            telefone=row["telefone"],
            email=row["email"],
            senha=row["senha_hash"],
            municipio=row["municipio"],
            bairro_residencia=row["bairro_residencia"],
            receber_avisos=bool(row["receber_avisos"]),
            status=row["status"],
            senha_ja_hash=True
        )
