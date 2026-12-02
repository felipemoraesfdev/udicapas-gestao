# Gestão do Projeto

## Metodologia

O projeto seguiu o **Scrum**, com as adaptações definidas para a disciplina:

- **Sprints com data fixa** (time-box), conforme o cronograma oficial do trabalho — 4 sprints no total.
- **Backlog do produto** priorizado pelo PO no Jira (histórias mais importantes no topo).
- **Sprint Planning** em duas partes: (1) o time escolhe as histórias do sprint; (2) quebra cada história em
  **subtarefas** e estima cada uma em **story points** na escala de **Fibonacci (1, 2, 3, 5, 8…)**.
- **Scrum board** com 3 colunas: *Itens pendentes → Em andamento → Itens concluídos*.
- **Sprint Review** ao final de cada sprint, mostrando o sistema funcionando (vídeo entregue no Teams).
- **Retrospectiva** curta após cada review (o que funcionou / o que melhorar).
- **Reuniões diárias** adaptadas: como o trabalho é individual, a "daily" virou uma **anotação rápida diária**
  (o que fiz, o que vou fazer, se estou com impedimento).
- Práticas de engenharia do XP: **testes automatizados**, *baby steps* e revisão de código antes do merge.

> ✏️ **PREENCHER:** cole um print do **backlog do Jira** aqui. Ex.: `![Backlog no Jira](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/jira-backlog.png)`

## Papéis

| Integrante | Papel Scrum | Contribuições |
|---|---|---|
| Felipe Santana Moraes (12511BSI236) | **Product Owner + Scrum Master + Desenvolvedor** | trabalho individual: escrita e priorização das histórias, organização do backlog e dos sprints, backend, frontend, testes e documentação |

## Números do projeto

| Indicador | Valor |
|---|---|
| Data do kick-off | **21/10/2026** (workshop de requisitos em 26/10/2026) |
| Total de sprints | **4** (S1 28/10–02/11 · S2 04/11–11/11 · S3 14/11–22/11 · S4 25/11–29/11) |
| Histórias no backlog inicial | **12** (US00 a US11) |
| Histórias entregues | **10** (incluindo a US00 de ajustes iniciais) |
| Subtarefas concluídas | **47** |
| Story points concluídos | **109** |
| Velocidade média (S2–S4) | **33.7 pontos/sprint** |
| Produtividade do time* | **2.5 histórias entregues por sprint** |
| Cerimônias realizadas | 4 plannings · 4 reviews · 4 retrospectivas |
| Testes automatizados | 28 testes (domínio, serviços e rotas web) |

<sub>* Definição da disciplina: média da quantidade de histórias entregues por sprint.</sub>

![Velocidade por sprint](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/velocidade.png)

## Sprints

### UDI Sprint 1 — 28/10/2026 a 02/11/2026

**Objetivo do sprint:** Preparar o projeto: repositório, tecnologias, escopo e backlog.

| História | Título | Tarefas | Pontos | Status |
|---|---|---|---|---|
| US00 | Ajustes iniciais do projeto | 4 | 8 | ✅ Concluída |

**Total:** 1 história(s), 4 tarefas, **8 story points**.

> ✏️ **PREENCHER:** cole aqui o print do *scrum board* e do **gráfico de burndown** do UDI Sprint 1
(Jira › Relatórios › Gráfico de burndown). Ex.: `![Burndown S1](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/burndown-s1.png)`

### UDI Sprint 2 — 04/11/2026 a 11/11/2026

**Objetivo do sprint:** Acesso seguro e catálogo de produtos pesquisável.

| História | Título | Tarefas | Pontos | Status |
|---|---|---|---|---|
| US01 | Login de funcionários | 6 | 13 | ✅ Concluída |
| US02 | Cadastro de produtos | 5 | 14 | ✅ Concluída |
| US03 | Busca e filtro de produtos | 4 | 8 | ✅ Concluída |

**Total:** 3 história(s), 15 tarefas, **35 story points**.

> ✏️ **PREENCHER:** cole aqui o print do *scrum board* e do **gráfico de burndown** do UDI Sprint 2
(Jira › Relatórios › Gráfico de burndown). Ex.: `![Burndown S2](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/burndown-s2.png)`

### UDI Sprint 3 — 14/11/2026 a 22/11/2026

**Objetivo do sprint:** Estoque com entradas, vendas com baixa automática e clientes.

| História | Título | Tarefas | Pontos | Status |
|---|---|---|---|---|
| US04 | Entrada de mercadorias no estoque | 5 | 10 | ✅ Concluída |
| US05 | Registrar venda | 6 | 20 | ✅ Concluída |
| US07 | Cadastro de clientes | 5 | 10 | ✅ Concluída |

**Total:** 3 história(s), 16 tarefas, **40 story points**.

> ✏️ **PREENCHER:** cole aqui o print do *scrum board* e do **gráfico de burndown** do UDI Sprint 3
(Jira › Relatórios › Gráfico de burndown). Ex.: `![Burndown S3](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/burndown-s3.png)`

### UDI Sprint 4 — 25/11/2026 a 29/11/2026

**Objetivo do sprint:** Informação para decisão: alertas, painel de vendas e comprovante.

| História | Título | Tarefas | Pontos | Status |
|---|---|---|---|---|
| US06 | Alerta de estoque baixo | 4 | 5 | ✅ Concluída |
| US08 | Painel de vendas (dashboard) | 5 | 14 | ✅ Concluída |
| US09 | Comprovante e histórico de vendas | 3 | 7 | ✅ Concluída |

**Total:** 3 história(s), 12 tarefas, **26 story points**.

> ✏️ **PREENCHER:** cole aqui o print do *scrum board* e do **gráfico de burndown** do UDI Sprint 4
(Jira › Relatórios › Gráfico de burndown). Ex.: `![Burndown S4](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/burndown-s4.png)`


## Transbordos

**Transbordo** é uma história prevista para um sprint que não foi finalizada nele.

Não houve transbordo de histórias entre os sprints 2, 3 e 4: optei por **planejar menos e entregar
tudo** (ex.: no Sprint 4, mais curto, entraram apenas histórias de 7 a 13 pontos). As histórias que não
foram feitas (US10 e US11) **nunca entraram em um sprint** — foram despriorizadas pelo PO por agregarem
menos valor que alertas, painel e comprovante.

## Backlog inicial × backlog final

**Backlog inicial** (histórias planejadas no Sprint 1, por ordem de prioridade do PO):

| ID | História | Prioridade |
|---|---|---|
| US00 | Ajustes iniciais do projeto | Highest |
| US01 | Login de funcionários | Highest |
| US02 | Cadastro de produtos | Highest |
| US03 | Busca e filtro de produtos | High |
| US04 | Entrada de mercadorias no estoque | High |
| US05 | Registrar venda | Highest |
| US07 | Cadastro de clientes | Medium |
| US06 | Alerta de estoque baixo | High |
| US08 | Painel de vendas (dashboard) | Medium |
| US09 | Comprovante e histórico de vendas | Medium |
| US10 | Cadastro de fornecedores | Low |
| US11 | Exportar relatório de vendas | Low |

**Backlog final** (histórias que sobraram e não foram entregues):

| ID | História | Prioridade |
|---|---|---|
| US10 | Cadastro de fornecedores | Low |
| US11 | Exportar relatório de vendas | Low |

**Discussão:** 9 das 11 histórias de produto (≈82%) foram entregues. O planejado
**não foi totalmente executado**, e isso foi uma decisão consciente: o núcleo do produto (vender com baixa de
estoque, saber o que repor e acompanhar o faturamento) foi priorizado. Fornecedores e exportação de relatório
são úteis, mas a loja consegue operar sem eles — exatamente o tipo de corte que o backlog priorizado permite
fazer sem comprometer o valor entregue.

> ✏️ **PREENCHER:** inclua prints do backlog do Jira no início (após o Sprint 1) e no fim (após o Sprint 4).
