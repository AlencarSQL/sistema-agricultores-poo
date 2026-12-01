from database.connection import DatabaseConnection
from models.usuario import Produtor, Comprador
from models.produto import Produto
from models.ponto_venda import PontoVenda
from models.pedido import Pedido
from models.pagamento import PagamentoPix, PagamentoCartao
from repositories.usuario_repository import UsuarioRepository
from repositories.produto_repository import ProdutoRepository
from repositories.feira_pedido_repository import FeiraPedidoRepository
from services.sistema_service import SistemaAgricultoresService


def popular_dados_iniciais(service: SistemaAgricultoresService):
    """Popula dados de exemplo da Secao 9.6 do Documento de Requisitos."""
    try:
        produtor = Produtor(
            nome_completo="Jose da Silva",
            cpf="111.222.333-44",
            telefone="(82) 99999-1111",
            email="ze@roca.com",
            senha="produtor123",
            municipio="Maceio",
            bairros_venda="Centro, Ponta Verde",
            nome_exibicao="Seu Ze da Roca",
            numero_registro="CAF-2026-001",
            nome_cooperativa="CoopAgri Alagoas"
        )
        produtor = service.cadastrar_usuario(produtor)

        comprador = Comprador(
            nome_completo="Maria Oliveira",
            cpf="555.666.777-88",
            telefone="(82) 98888-2222",
            email="maria@email.com",
            senha="comprador123",
            municipio="Maceio",
            bairro_residencia="Centro",
            receber_avisos=True
        )
        service.cadastrar_usuario(comprador)

        service.cadastrar_produto(Produto(
            id_produtor=produtor.id_usuario,
            nome="Macaxeira",
            categoria="Raizes e tuberculos",
            preco=4.50,
            unidade_venda="kg",
            quantidade_disponivel=30.0,
            descricao="Macaxeira manteiga colhida no dia",
            sem_agrotoxico=True,
            direto_da_roca=True
        ))
        service.cadastrar_produto(Produto(
            id_produtor=produtor.id_usuario,
            nome="Abacaxi",
            categoria="Frutas",
            preco=6.00,
            unidade_venda="unidade",
            quantidade_disponivel=20.0,
            descricao="Abacaxi perola doce",
            sem_agrotoxico=True,
            direto_da_roca=True
        ))
        service.divulgar_feira(PontoVenda(
            id_produtor=produtor.id_usuario,
            local_venda="Praca Deodoro",
            bairro="Centro",
            municipio="Maceio",
            data_venda="05/12/2026",
            horario_inicio="07:00",
            horario_fim="12:00"
        ))
    except Exception:
        pass


def menu_produtor(produtor: Produtor, service: SistemaAgricultoresService):
    while True:
        print(f"\n=== PAINEL DO PRODUTOR: {produtor.nome_exibicao} ===")
        for opcao in produtor.exibir_painel():
            print(opcao)
        escolha = input("Escolha uma opcao: ").strip()

        try:
            if escolha == "1":
                nome = input("Nome do produto: ")
                cat = input("Categoria (Frutas/Raizes/Verduras): ")
                preco = float(input("Preco (R$): "))
                unid = input("Unidade (kg/unidade/maco): ")
                qtd = float(input("Quantidade disponivel: "))
                agro = input("Sem agrotoxico? (s/n): ").lower() == "s"
                roca = input("Direto da roca? (s/n): ").lower() == "s"
                p = Produto(produtor.id_usuario, nome, cat, preco, unid, qtd, "", agro, roca)
                service.cadastrar_produto(p)
                print("Produto salvo com sucesso!")

            elif escolha == "2":
                produtos = service.prod_repo.listar_por_produtor(produtor.id_usuario)
                for p in produtos:
                    print(f"[{p.id_produto}] {p.nome} - R$ {p.preco:.2f}/{p.unidade_venda} | Estoque: {p.quantidade_disponivel}")
                if produtos and input("Deseja ajustar estoque de algum? (s/n): ").lower() == "s":
                    pid = int(input("ID do produto: "))
                    nova = float(input("Nova quantidade: "))
                    service.ajustar_estoque(pid, produtor.id_usuario, nova)
                    print("Estoque atualizado com sucesso!")

            elif escolha == "3":
                local = input("Local (Praca/Feira/Rua): ")
                bairro = input("Bairro: ")
                data = input("Data (dd/mm/aaaa): ")
                ini = input("Horario inicio (hh:mm): ")
                fim = input("Horario fim (hh:mm): ")
                pv = PontoVenda(produtor.id_usuario, local, bairro, produtor.municipio, data, ini, fim)
                service.divulgar_feira(pv)
                print("Venda divulgada com sucesso! Compradores proximos serao avisados.")

            elif escolha == "4":
                pedidos = service.historico_pedidos(produtor)
                for ped in pedidos:
                    print(f"ID {ped['id_pedido']} | {ped['numero_pedido']} | Total: R$ {ped['valor_total']:.2f} | Status: {Pedido.STATUS_MAP[ped['status']]}")
                if pedidos:
                    pid = int(input("ID do pedido para atualizar (0 para voltar): "))
                    if pid != 0:
                        st = int(input("Novo status (2=Aceitar, 3=Recusar, 4=Entregue/Retirado): "))
                        service.alterar_status_pedido(pid, st)
                        print("Status do pedido atualizado!")

            elif escolha == "5":
                for ped in service.historico_pedidos(produtor):
                    print(f"{ped['numero_pedido']} | R$ {ped['valor_total']:.2f} | {Pedido.STATUS_MAP[ped['status']]}")

            elif escolha == "0":
                break
        except Exception as e:
            print(f"Erro: {e}")


def menu_comprador(comprador: Comprador, service: SistemaAgricultoresService):
    while True:
        print(f"\n=== AREA DO COMPRADOR: {comprador.nome_completo} ===")
        for opcao in comprador.exibir_painel():
            print(opcao)
        escolha = input("Escolha uma opcao: ").strip()

        try:
            if escolha == "1":
                termo = input("Buscar produto (Enter para todos): ")
                agro = input("Apenas sem agrotoxico? (s/n): ").lower() == "s"
                resultados = service.buscar_produtos(termo, agro)
                if not resultados:
                    print("Nenhum produto encontrado.")
                for r in resultados:
                    selos = []
                    if r["sem_agrotoxico"]:
                        selos.append("Sem agrotoxico")
                    if r["direto_da_roca"]:
                        selos.append("Direto da roca")
                    print(f"[{r['id_produto']}] {r['nome']} - R$ {r['preco']:.2f}/{r['unidade_venda']} | Disp: {r['quantidade_disponivel']} | Produtor: {r['nome_exibicao']} ({', '.join(selos)})")

            elif escolha == "2":
                bairro = input("Filtrar por bairro (Enter para todos): ")
                feiras = service.buscar_feiras(bairro)
                for f in feiras:
                    print(f"{f['data_venda']} ({f['horario_inicio']}-{f['horario_fim']}) | {f['local_venda']} - {f['bairro']} | Produtor: {f['nome_exibicao']}")

            elif escolha == "3":
                pid = int(input("ID do produto: "))
                qtd = float(input("Quantidade desejada: "))
                rec = input("Recebimento (Retirada/Entrega): ")
                pg = input("Pagamento (1=Pix, 2=Cartao): ").strip()
                metodo = PagamentoPix() if pg == "1" else PagamentoCartao()
                pedido, recibo = service.realizar_pedido_e_pagar(comprador.id_usuario, pid, qtd, rec, metodo)
                print(f"Pedido {pedido.numero_pedido} confirmado! Total: R$ {pedido.valor_total:.2f}")
                print(f"Comprovante: {recibo['detalhe']}")

            elif escolha == "4":
                for ped in service.historico_pedidos(comprador):
                    print(f"{ped['numero_pedido']} | R$ {ped['valor_total']:.2f} | {Pedido.STATUS_MAP[ped['status']]}")

            elif escolha == "0":
                break
        except Exception as e:
            print(f"Erro: {e}")


def main():
    db = DatabaseConnection()
    db.initialize_schema()
    service = SistemaAgricultoresService(
        UsuarioRepository(db),
        ProdutoRepository(db),
        FeiraPedidoRepository(db)
    )
    popular_dados_iniciais(service)

    while True:
        print("\n=== SISTEMA DE APOIO A PEQUENOS AGRICULTORES ===")
        print("1 - Entrar (Login)")
        print("2 - Cadastrar Produtor")
        print("3 - Cadastrar Comprador")
        print("0 - Encerrar")
        op = input("Opcao: ").strip()

        try:
            if op == "1":
                print("Dica de teste -> Produtor: ze@roca.com / produtor123 | Comprador: maria@email.com / comprador123")
                login = input("E-mail ou CPF: ")
                senha = input("Senha: ")
                usuario = service.autenticar(login, senha)
                if isinstance(usuario, Produtor):
                    menu_produtor(usuario, service)
                elif isinstance(usuario, Comprador):
                    menu_comprador(usuario, service)

            elif op == "2":
                u = Produtor(
                    nome_completo=input("Nome completo: "),
                    cpf=input("CPF (000.000.000-00): "),
                    telefone=input("Telefone: "),
                    email=input("E-mail: "),
                    senha=input("Senha (min 8 chars): "),
                    municipio=input("Municipio: "),
                    bairros_venda=input("Bairros de venda: "),
                    nome_exibicao=input("Nome da banca (opcional): ")
                )
                service.cadastrar_usuario(u)
                print("Produtor cadastrado com sucesso!")

            elif op == "3":
                u = Comprador(
                    nome_completo=input("Nome completo: "),
                    cpf=input("CPF (000.000.000-00): "),
                    telefone=input("Telefone: "),
                    email=input("E-mail: "),
                    senha=input("Senha (min 8 chars): "),
                    municipio=input("Municipio: "),
                    bairro_residencia=input("Bairro de residencia: "),
                    receber_avisos=input("Receber avisos de feiras? (s/n): ").lower() == "s"
                )
                service.cadastrar_usuario(u)
                print("Comprador cadastrado com sucesso!")

            elif op == "0":
                break
        except Exception as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    main()
