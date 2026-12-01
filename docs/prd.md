# PRD - Product Requirements Document
## Sistema de Apoio a Pequenos Agricultores

### 1. Problema e Objetivo
Pequenos produtores rurais comercializam alimentos (como macaxeira e abacaxi) em feiras, pracas e ruas sem que os moradores da regiao saibam onde e quando eles estao vendendo. O sistema conecta produtores locais diretamente aos compradores, eliminando intermediarios e permitindo pedidos e pagamentos dentro da plataforma.

### 2. Perfis de Usuario
- **Produtor Rural:** Cadastra-se apenas com CPF (licenca rural e selo de cooperativa sao diferenciais opcionais), gerencia produtos e estoque e divulga pontos de venda.
- **Comprador:** Pesquisa produtos por nome e diferenciais (*Sem agrotoxico*, *Direto da roca*), visualiza feiras proximas, realiza pedidos de um produtor por vez e paga via Pix ou cartao.

### 3. Requisitos Funcionais Implementados (Minimo 7)
1. **RF001 / RF002:** Cadastro separado de Produtor e Comprador com validacao de CPF e hash de senha.
2. **RF003:** Autenticacao por e-mail ou CPF direcionando ao painel correspondente.
3. **RF006 / RF007:** Cadastro de produtos com flags de producao sem agrotoxico e direto da roca.
4. **RF008:** Gerenciamento de estoque com bloqueio de saldo negativo e baixa automatica na compra.
5. **RF009:** Divulgacao de ponto de venda (feira/praca) com validacao de horario.
6. **RF010 / RF011:** Pesquisa de produtos disponiveis com filtro por termo e selo sem agrotoxico.
7. **RF013:** Consulta de feiras ativas por bairro.
8. **RF015 / RF016 / RF017 / RF018:** Realizacao de pedido, pagamento polimorfico (Pix/Cartao), gestao de status pelo produtor e historico.
