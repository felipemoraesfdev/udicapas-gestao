<p align="center"><img src="https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/logo-horizontal.png" alt="UdiCapas Gestão" width="460"></p>

# UdiCapas Gestão

**UdiCapas Gestão** é um sistema web de **controle de estoque e vendas** feito para lojas de capinhas,
películas, smartwatches e acessórios de celular. Ele substitui o caderno e a planilha do balcão: o funcionário
encontra rapidamente o produto pelo **modelo do celular do cliente**, registra a venda com o **estoque sendo
baixado automaticamente**, emite o **comprovante** e o gerente acompanha **faturamento, mais vendidos e o que
precisa ser reposto** num painel.

| | |
|---|---|
| **Disciplina** | Processos de Desenvolvimento de Software (PDS) — BSI / FACOM / UFU — 2026-2 |
| **Professora** | Profa. Dra. Fabíola S. F. Pereira |
| **Metodologia** | Scrum (4 sprints) com gestão no Jira |
| **Tecnologias** | Python 3 · Flask · SQLite · HTML/CSS/JavaScript · unittest |
| **Código** | pasta raiz deste repositório (ver `README.md` para executar) |

## Motivação

Uma loja de acessórios para celular vende **muitos itens baratos e muito parecidos**: a mesma capinha existe
para dezenas de modelos (iPhone 13, iPhone 15, Galaxy A54…). No dia a dia isso gera três problemas bem
concretos:

1. **"Tem pra esse celular?"** — o vendedor perde tempo procurando no estoque físico, e às vezes diz que não tem
   um produto que está na prateleira (ou o contrário).
2. **Estoque furado** — sem baixa automática, a loja só percebe que um item acabou quando o cliente pede.
3. **Decisão no escuro** — não se sabe com clareza o que mais vende, quanto se faturou na semana ou qual
   forma de pagamento predomina.

Escolhi este tema porque ele vem de uma **realidade próxima a mim**: trabalho com a divulgação da
**UdiCapas**, loja de capinhas, smartwatches e acessórios em Uberlândia, criando as artes de posts e stories.
Isso me deu contato direto com o domínio e com as dores da loja — exatamente o que um **Product Owner** precisa
— e permitiu escrever histórias de usuário baseadas em situações reais de venda e estoque.

## Telas do sistema

| Login | Painel (dashboard) |
|---|---|
| ![Login](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/00-login.png) | ![Painel](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/01-painel.png) |
| **Nova venda (carrinho)** | **Comprovante** |
| ![Nova venda](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/06-nova-venda.png) | ![Comprovante](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/07-comprovante.png) |
| **Produtos — busca por modelo** | **Estoque e alertas** |
| ![Busca](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/03-busca-filtro.png) | ![Estoque](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/05-estoque.png) |
| **Cadastro de produto** | **Histórico do cliente** |
| ![Cadastro](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/04-cadastro-produto.png) | ![Cliente](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/telas/10-cliente-historico.png) |

## Navegação da Wiki

1. [[Requisitos]] — histórias de usuário, requisitos não-funcionais e o que foi entregue
2. [[Gestão do Projeto|Gestão-do-Projeto]] — Scrum, papéis, números, sprints, backlog inicial × final
3. [[Análise e Projeto|Análise-e-Projeto]] — arquitetura, componentes, UML e princípios de projeto
4. [[Conclusão]] — lições aprendidas e dificuldades
