# Requisitos

Os requisitos funcionais foram escritos como **histórias de usuário** no formato
*"Como um [tipo de usuário], eu gostaria de [algo], para [benefício]"*, seguindo os **3 C's**
(Cartão, Conversa e Confirmação) e os critérios **INVEST**. A **confirmação** de cada história está nos
seus critérios de aceitação, validados nas reuniões de *review*.

**Atores:** 👔 **Gerente** (dono/gerente da loja — acesso total) e 🧑‍💼 **Vendedor** (atendente do balcão).

## Histórias do projeto

| ID | História | Descrição | Pontos | Status |
|---|---|---|---|---|
| US00 | Ajustes iniciais do projeto | História padrão do Sprint 1 (repositório, tecnologias, escopo, backlog). | 8 | ✅ Entregue (Sprint 1) |
| **US01** | Login de funcionários | Como funcionário da loja, eu gostaria de entrar no sistema com e-mail e senha, para que somente a equipe tenha acesso aos dados da loja. | 13 | ✅ Entregue (Sprint 2) |
| **US02** | Cadastro de produtos | Como gerente, eu gostaria de cadastrar, editar e remover produtos (capinhas, películas, smartwatches e acessórios) com preço e modelo compatível, para manter o catálogo da loja atualizado. | 14 | ✅ Entregue (Sprint 2) |
| **US03** | Busca e filtro de produtos | Como vendedor, eu gostaria de buscar produtos pelo nome, modelo do celular ou código e filtrar por categoria, para responder rápido ao cliente no balcão. | 8 | ✅ Entregue (Sprint 2) |
| **US04** | Entrada de mercadorias no estoque | Como gerente, eu gostaria de registrar a entrada de mercadorias no estoque, para que a quantidade disponível de cada produto esteja sempre correta. | 10 | ✅ Entregue (Sprint 3) |
| **US05** | Registrar venda | Como vendedor, eu gostaria de registrar uma venda com vários produtos e a forma de pagamento, para que o estoque seja baixado automaticamente. | 20 | ✅ Entregue (Sprint 3) |
| **US07** | Cadastro de clientes | Como vendedor, eu gostaria de cadastrar clientes e ver o histórico de compras de cada um, para oferecer um atendimento personalizado. | 10 | ✅ Entregue (Sprint 3) |
| **US06** | Alerta de estoque baixo | Como gerente, eu gostaria de ver quais produtos estão abaixo do estoque mínimo, para repor antes que acabem. | 5 | ✅ Entregue (Sprint 4) |
| **US08** | Painel de vendas (dashboard) | Como gerente, eu gostaria de um painel com faturamento, ticket médio e produtos mais vendidos, para tomar decisões de compra e reposição. | 14 | ✅ Entregue (Sprint 4) |
| **US09** | Comprovante e histórico de vendas | Como vendedor, eu gostaria de emitir um comprovante da venda e consultar as vendas por período, para entregar ao cliente e conferir o caixa. | 7 | ✅ Entregue (Sprint 4) |
| **US10** | Cadastro de fornecedores | Como gerente, eu gostaria de cadastrar fornecedores e vinculá-los às entradas de mercadoria, para saber de quem comprar cada produto. | 8 | ⏳ Não entregue (backlog final) |
| **US11** | Exportar relatório de vendas | Como gerente, eu gostaria de exportar as vendas do mês em planilha, para enviar ao contador. | 4 | ⏳ Não entregue (backlog final) |

**Resultado:** 9 de 11 histórias de produto entregues (+ a história de ajustes iniciais).
As histórias US10 e US11 foram priorizadas como *Low* pelo PO e ficaram para uma próxima versão.

> Obs.: a numeração segue a ordem em que as histórias foram **escritas**; a ordem de **implementação** seguiu a
> prioridade do PO (por isso a US07 entrou antes da US06).

### Detalhamento (critérios de aceitação e tarefas)

<details><summary><b>US01 — Login de funcionários</b> (Sprint 2)</summary>

- **História:** Como funcionário da loja, eu gostaria de entrar no sistema com e-mail e senha, para que somente a equipe tenha acesso aos dados da loja.
- **Critérios de aceitação (verso do cartão):**
  - Login com e-mail e senha válidos leva ao painel
  - Senha errada mostra mensagem genérica de erro
  - Páginas internas exigem login; vendedor não acessa telas exclusivas do gerente
  - Senhas armazenadas com hash
- **Tarefas (subtarefas no Jira):**
  - Modelar entidade Usuario e perfis (Gerente/Vendedor) — **2 pts**
  - Criar tabela de usuários e repositório — **2 pts**
  - Implementar AuthService com hash de senha — **3 pts**
  - Construir tela de login — **2 pts**
  - Controle de sessão, logout e bloqueio de páginas por perfil — **3 pts**
  - Testes automatizados de login — **1 pts**

</details>
<details><summary><b>US02 — Cadastro de produtos</b> (Sprint 2)</summary>

- **História:** Como gerente, eu gostaria de cadastrar, editar e remover produtos (capinhas, películas, smartwatches e acessórios) com preço e modelo compatível, para manter o catálogo da loja atualizado.
- **Critérios de aceitação (verso do cartão):**
  - Campos obrigatórios: nome, categoria e preço de venda
  - Preço de venda deve ser maior que zero
  - Produto removido some do catálogo, mas vendas antigas continuam visíveis
- **Tarefas (subtarefas no Jira):**
  - Entidade Produto e enum Categoria com validações — **3 pts**
  - Tabela e repositório de produtos (SQLite) — **3 pts**
  - ProdutoService: cadastrar, editar e remover — **3 pts**
  - Formulário de cadastro/edição de produto — **3 pts**
  - Testes de unidade do produto — **2 pts**

</details>
<details><summary><b>US03 — Busca e filtro de produtos</b> (Sprint 2)</summary>

- **História:** Como vendedor, eu gostaria de buscar produtos pelo nome, modelo do celular ou código e filtrar por categoria, para responder rápido ao cliente no balcão.
- **Critérios de aceitação (verso do cartão):**
  - Busca por 'iphone 15' retorna produtos compatíveis com iPhone 15
  - Filtro por categoria e opção 'só com estoque'
- **Tarefas (subtarefas no Jira):**
  - Regra de busca por termo (nome, modelo, SKU) — **2 pts**
  - Filtro por categoria e disponibilidade — **2 pts**
  - Tela de listagem de produtos com filtros — **3 pts**
  - Testes da busca — **1 pts**

</details>
<details><summary><b>US04 — Entrada de mercadorias no estoque</b> (Sprint 3)</summary>

- **História:** Como gerente, eu gostaria de registrar a entrada de mercadorias no estoque, para que a quantidade disponível de cada produto esteja sempre correta.
- **Critérios de aceitação (verso do cartão):**
  - Quantidade deve ser positiva
  - Entrada aparece no histórico com data e observação
- **Tarefas (subtarefas no Jira):**
  - Entidade Movimentacao e repositório — **2 pts**
  - EstoqueService: registrar entrada — **2 pts**
  - Tela de estoque com formulário de entrada — **3 pts**
  - Histórico de movimentações — **2 pts**
  - Testes do estoque — **1 pts**

</details>
<details><summary><b>US05 — Registrar venda</b> (Sprint 3)</summary>

- **História:** Como vendedor, eu gostaria de registrar uma venda com vários produtos e a forma de pagamento, para que o estoque seja baixado automaticamente.
- **Critérios de aceitação (verso do cartão):**
  - Não permite vender mais do que há em estoque (nada é gravado se um item falhar)
  - Pix tem 5% de desconto
  - Cada venda gera movimentação de saída
- **Tarefas (subtarefas no Jira):**
  - Entidades Venda e ItemVenda — **3 pts**
  - Formas de pagamento (Pix com desconto, dinheiro, cartões) — **3 pts**
  - VendaService com baixa de estoque transacional — **5 pts**
  - Tela de nova venda com carrinho em JavaScript — **5 pts**
  - API de busca de produtos para o carrinho — **2 pts**
  - Testes da venda — **2 pts**

</details>
<details><summary><b>US07 — Cadastro de clientes</b> (Sprint 3)</summary>

- **História:** Como vendedor, eu gostaria de cadastrar clientes e ver o histórico de compras de cada um, para oferecer um atendimento personalizado.
- **Critérios de aceitação (verso do cartão):**
  - Nome obrigatório; telefone com DDD válido
  - Venda pode ser associada a um cliente
  - Tela do cliente mostra compras e total gasto
- **Tarefas (subtarefas no Jira):**
  - Entidade Cliente e repositório — **2 pts**
  - ClienteService — **2 pts**
  - Telas de lista, cadastro e edição de clientes — **3 pts**
  - Tela de histórico de compras do cliente — **2 pts**
  - Testes de clientes — **1 pts**

</details>
<details><summary><b>US06 — Alerta de estoque baixo</b> (Sprint 4)</summary>

- **História:** Como gerente, eu gostaria de ver quais produtos estão abaixo do estoque mínimo, para repor antes que acabem.
- **Critérios de aceitação (verso do cartão):**
  - Produto com quantidade ≤ mínimo aparece no alerta
  - Menu mostra a quantidade de alertas
- **Tarefas (subtarefas no Jira):**
  - Regra de estoque mínimo no Produto — **1 pts**
  - Lista de alertas na tela de estoque e no painel — **2 pts**
  - Contador de alertas no menu lateral — **1 pts**
  - Testes do alerta — **1 pts**

</details>
<details><summary><b>US08 — Painel de vendas (dashboard)</b> (Sprint 4)</summary>

- **História:** Como gerente, eu gostaria de um painel com faturamento, ticket médio e produtos mais vendidos, para tomar decisões de compra e reposição.
- **Critérios de aceitação (verso do cartão):**
  - Mostra vendas e faturamento de hoje e dos últimos 30 dias
  - Gráfico dos últimos 7 dias
  - Ranking dos 5 mais vendidos
- **Tarefas (subtarefas no Jira):**
  - DashboardService (indicadores) — **5 pts**
  - Gráfico de faturamento dos últimos 7 dias — **3 pts**
  - Ranking de produtos mais vendidos — **2 pts**
  - Layout da tela de painel — **3 pts**
  - Testes do painel — **1 pts**

</details>
<details><summary><b>US09 — Comprovante e histórico de vendas</b> (Sprint 4)</summary>

- **História:** Como vendedor, eu gostaria de emitir um comprovante da venda e consultar as vendas por período, para entregar ao cliente e conferir o caixa.
- **Critérios de aceitação (verso do cartão):**
  - Comprovante pode ser impresso/salvo em PDF
  - Lista de vendas filtra por período e mostra o total
- **Tarefas (subtarefas no Jira):**
  - Tela de comprovante de venda — **2 pts**
  - Layout de impressão (CSS print) — **2 pts**
  - Lista de vendas com filtro por período — **3 pts**

</details>
<details><summary><b>US10 — Cadastro de fornecedores</b> (backlog)</summary>

- **História:** Como gerente, eu gostaria de cadastrar fornecedores e vinculá-los às entradas de mercadoria, para saber de quem comprar cada produto.
- **Critérios de aceitação (verso do cartão):**
  - Fornecedor com nome, CNPJ e contato
- **Tarefas (subtarefas no Jira):**
  - Entidade Fornecedor e repositório — **2 pts**
  - Telas de fornecedor — **3 pts**
  - Vincular fornecedor à entrada de estoque — **3 pts**

</details>
<details><summary><b>US11 — Exportar relatório de vendas</b> (backlog)</summary>

- **História:** Como gerente, eu gostaria de exportar as vendas do mês em planilha, para enviar ao contador.
- **Critérios de aceitação (verso do cartão):**
  - Arquivo CSV/Excel com data, itens, pagamento e total
- **Tarefas (subtarefas no Jira):**
  - Gerar arquivo CSV das vendas do período — **3 pts**
  - Botão de exportação na tela de vendas — **1 pts**

</details>

## Requisitos não-funcionais

| ID | Categoria | Descrição |
|---|---|---|
| **RNF01** | Usabilidade | Uma venda simples (1 produto) deve poder ser registrada em menos de 1 minuto, com busca dinâmica e carrinho na mesma tela. |
| **RNF02** | Segurança | Senhas armazenadas apenas como hash (PBKDF2/scrypt via Werkzeug); páginas internas exigem login e telas de gestão são exclusivas do perfil Gerente. |
| **RNF03** | Integridade dos dados | Uma venda é gravada por completo ou não é gravada: venda e itens na mesma transação, e o estoque é validado antes de gravar. |
| **RNF04** | Portabilidade | Executa em Windows, Linux e macOS com Python 3.10+, sem instalar servidor de banco (SQLite em arquivo). |
| **RNF05** | Desempenho | Páginas devem carregar em menos de 1 segundo em uso local com o volume de uma loja (até alguns milhares de produtos e vendas). |
| **RNF06** | Manutenibilidade | Arquitetura em camadas com interfaces para os repositórios e testes automatizados executados a cada história concluída (critério de pronto). |

Como recomendado no Scrum, os RNFs entraram no **critério de pronto (Definition of Done)** de cada história:

- revisão do próprio código antes de cada commit (checagem pelos testes automatizados);
- testes automatizados passando (`python -m unittest discover -s tests`);
- tela conferida com o PO (aceite na *review*);
- nenhum acesso a banco fora da camada de repositórios.
