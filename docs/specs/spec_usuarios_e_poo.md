# Spec 01 - Modelagem de Usuarios e Pilares de POO
- **Requisitos:** RF001, RF002, RF003.
- **Classes:** `Usuario` (abstrata), `Produtor` (concreta), `Comprador` (concreta).
- **Regras:**
  - O CPF e validado na instanciacao e exposto apenas via `@property` somente leitura.
  - A senha e convertida em hash imediatamente no construtor, nunca sendo armazenada em texto puro.
  - O metodo `exibir_painel()` e sobrescrito em cada subclasse para retornar as operacoes especificas do perfil.
