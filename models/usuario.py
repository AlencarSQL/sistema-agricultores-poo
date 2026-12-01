from abc import ABC, abstractmethod
import hashlib


class Usuario(ABC):
    """
    PILAR 1 - ABSTRACAO:
    Classe abstrata base para os usuarios do sistema (Produtor e Comprador).
    Define atributos compartilhados e o contrato polimorfico exibir_painel().
    """

    def __init__(self, nome_completo: str, cpf: str, telefone: str, email: str,
                 senha: str, municipio: str, id_usuario: int = None,
                 status: int = 1, senha_ja_hash: bool = False):
        self.id_usuario = id_usuario
        self.nome_completo = nome_completo
        # PILAR 2 - ENCAPSULAMENTO: atributos privados protegidos por properties
        self.__cpf = self._validar_cpf(cpf)
        self.telefone = telefone
        self.email = email
        self.__senha_hash = senha if senha_ja_hash else self._gerar_hash(senha)
        self.municipio = municipio
        self.status = status

    @property
    def cpf(self) -> str:
        """CPF encapsulado: leitura permitida, alteracao bloqueada (RF001/RF002)."""
        return self.__cpf

    @property
    def senha_hash(self) -> str:
        return self.__senha_hash

    @staticmethod
    def _validar_cpf(cpf: str) -> str:
        apenas_digitos = "".join(filter(str.isdigit, cpf))
        if len(apenas_digitos) != 11 or apenas_digitos == apenas_digitos[0] * 11:
            raise ValueError("CPF invalido: deve conter 11 digitos validos.")
        return f"{apenas_digitos[:3]}.{apenas_digitos[3:6]}.{apenas_digitos[6:9]}-{apenas_digitos[9:]}"

    @staticmethod
    def _gerar_hash(senha: str) -> str:
        if len(senha) < 8:
            raise ValueError("A senha deve ter no minimo 8 caracteres.")
        return hashlib.sha256(senha.encode("utf-8")).hexdigest()

    def verificar_senha(self, senha_plana: str) -> bool:
        return self.__senha_hash == hashlib.sha256(senha_plana.encode("utf-8")).hexdigest()

    @abstractmethod
    def get_tipo_perfil(self) -> str:
        pass

    @abstractmethod
    def exibir_painel(self) -> list[str]:
        """PILAR 4 - POLIMORFISMO: cada subclasse retorna seu proprio menu operacional."""
        pass


class Produtor(Usuario):
    """
    PILAR 3 - HERANCA:
    Herda dados e validacoes de Usuario e adiciona atributos especificos do produtor rural.
    """

    def __init__(self, nome_completo: str, cpf: str, telefone: str, email: str,
                 senha: str, municipio: str, bairros_venda: str,
                 nome_exibicao: str = None, numero_registro: str = None,
                 nome_cooperativa: str = None, id_usuario: int = None,
                 status: int = 1, senha_ja_hash: bool = False):
        super().__init__(nome_completo, cpf, telefone, email, senha, municipio,
                         id_usuario, status, senha_ja_hash)
        self.nome_exibicao = nome_exibicao or nome_completo.split()[0]
        self.bairros_venda = bairros_venda
        self.numero_registro = numero_registro
        self.nome_cooperativa = nome_cooperativa

    def get_tipo_perfil(self) -> str:
        return "PRODUTOR"

    def exibir_painel(self) -> list[str]:
        return [
            "1 - Cadastrar Produto (RF006/RF007)",
            "2 - Listar Meus Produtos e Ajustar Estoque (RF008)",
            "3 - Divulgar Ponto de Venda / Feira (RF009)",
            "4 - Gerenciar Pedidos Recebidos (RF017)",
            "5 - Consultar Historico de Vendas (RF018)",
            "0 - Sair"
        ]


class Comprador(Usuario):
    """
    PILAR 3 - HERANCA:
    Herda de Usuario e especializa o perfil do consumidor local.
    """

    def __init__(self, nome_completo: str, cpf: str, telefone: str, email: str,
                 senha: str, municipio: str, bairro_residencia: str,
                 receber_avisos: bool = False, id_usuario: int = None,
                 status: int = 1, senha_ja_hash: bool = False):
        super().__init__(nome_completo, cpf, telefone, email, senha, municipio,
                         id_usuario, status, senha_ja_hash)
        self.bairro_residencia = bairro_residencia
        self.receber_avisos = receber_avisos

    def get_tipo_perfil(self) -> str:
        return "COMPRADOR"

    def exibir_painel(self) -> list[str]:
        return [
            "1 - Pesquisar e Filtrar Produtos (RF010/RF011)",
            "2 - Ver Feiras e Pontos de Venda Proximos (RF013)",
            "3 - Realizar Pedido e Pagar (RF015/RF016)",
            "4 - Consultar Meu Historico de Pedidos (RF018)",
            "0 - Sair"
        ]
