import uuid
from models.usuario import Usuario
from models.produto import Produto
from models.ponto_venda import PontoVenda
from models.pedido import Pedido, ItemPedido
from models.pagamento import MetodoPagamento
from repositories.usuario_repository import UsuarioRepository
from repositories.produto_repository import ProdutoRepository
from repositories.feira_pedido_repository import FeiraPedidoRepository


class SistemaAgricultoresService:
    """Camada de servico que orquestra regras de negocio e persistencia."""

    def __init__(self, user_repo: UsuarioRepository, prod_repo: ProdutoRepository,
                 fp_repo: FeiraPedidoRepository):
        self.user_repo = user_repo
        self.prod_repo = prod_repo
        self.fp_repo = fp_repo

    def cadastrar_usuario(self, usuario: Usuario) -> Usuario:
        return self.user_repo.salvar(usuario)

    def autenticar(self, login: str, senha: str) -> Usuario:
        usuario = self.user_repo.buscar_por_login(login)
        if not usuario or not usuario.verificar_senha(senha):
            raise ValueError("Usuario ou senha invalidos.")
        if usuario.status != 1:
            raise ValueError("Conta inativa ou pendente de confirmacao.")
        return usuario

    def cadastrar_produto(self, produto: Produto) -> Produto:
        return self.prod_repo.salvar(produto)

    def ajustar_estoque(self, id_produto: int, id_produtor: int, nova_qtd: float) -> Produto:
        produto = self.prod_repo.buscar_por_id(id_produto)
        if not produto or produto.id_produtor != id_produtor:
            raise ValueError("Produto nao encontrado para este produtor.")
        produto.quantidade_disponivel = nova_qtd
        if nova_qtd > 0 and produto.status == 3:
            produto.status = 1
        self.prod_repo.atualizar_estoque(produto)
        return produto

    def divulgar_feira(self, ponto: PontoVenda) -> PontoVenda:
        return self.fp_repo.salvar_ponto_venda(ponto)

    def buscar_produtos(self, termo: str = "", sem_agrotoxico: bool = False) -> list[dict]:
        return self.prod_repo.pesquisar_disponiveis(termo, sem_agrotoxico)

    def buscar_feiras(self, bairro: str = "") -> list[dict]:
        return self.fp_repo.listar_feiras_ativas(bairro)

    def realizar_pedido_e_pagar(self, id_comprador: int, id_produto: int,
                                quantidade: float, forma_recebimento: str,
                                metodo_pagamento: MetodoPagamento) -> tuple[Pedido, dict]:
        produto = self.prod_repo.buscar_por_id(id_produto)
        if not produto or produto.status != 1:
            raise ValueError("Produto indisponivel.")
        if quantidade > produto.quantidade_disponivel:
            raise ValueError("A quantidade informada e maior que a disponivel.")

        item = ItemPedido(produto.id_produto, produto.nome, quantidade, produto.preco)
        num_pedido = f"PED-{uuid.uuid4().hex[:6].upper()}"
        pedido = Pedido(
            numero_pedido=num_pedido,
            id_comprador=id_comprador,
            id_produtor=produto.id_produtor,
            forma_recebimento=forma_recebimento,
            forma_pagamento=metodo_pagamento.__class__.__name__,
            itens=[item],
            status=0
        )
        pedido = self.fp_repo.salvar_pedido(pedido)

        recibo = metodo_pagamento.processar(pedido.valor_total)
        if recibo["status"] == "APROVADO":
            produto.baixar_estoque(quantidade)
            self.prod_repo.atualizar_estoque(produto)
            pedido.status = 1
            self.fp_repo.atualizar_status_pedido(pedido.id_pedido, 1)

        return pedido, recibo

    def alterar_status_pedido(self, id_pedido: int, novo_status: int):
        self.fp_repo.atualizar_status_pedido(id_pedido, novo_status)

    def historico_pedidos(self, usuario: Usuario) -> list[dict]:
        return self.fp_repo.listar_pedidos_usuario(usuario.id_usuario, usuario.get_tipo_perfil())
