<p align="center">
  <img src="docs/img/logo-horizontal.png" alt="UdiCapas Gestão" width="420">
</p>

<p align="center">
  Sistema web de <b>estoque e vendas</b> para lojas de capinhas, películas, smartwatches e acessórios de celular.<br>
  Trabalho Final de <b>Processos de Desenvolvimento de Software (PDS)</b> — BSI / FACOM / UFU — 2026-2
</p>

---

![Painel do sistema](docs/img/telas/01-painel.png)

## ✨ O que o sistema faz

| Funcionalidade | História |
|---|---|
| Login de funcionários com perfis **Gerente** e **Vendedor** | US01 |
| Cadastro, edição e remoção de produtos (categoria, modelo compatível, SKU, preços) | US02 |
| Busca por nome / modelo do celular / SKU e filtro por categoria | US03 |
| Entrada de mercadorias com histórico de movimentações | US04 |
| Venda com carrinho, vários itens, forma de pagamento (Pix com 5% de desconto) e baixa automática de estoque | US05 |
| Alerta de produtos abaixo do estoque mínimo | US06 |
| Cadastro de clientes com histórico de compras | US07 |
| Painel com faturamento, ticket médio, gráfico dos últimos 7 dias e mais vendidos | US08 |
| Comprovante de venda para imprimir/PDF e lista de vendas por período | US09 |

📚 **Documentação completa (relatório):** veja a [Wiki do projeto](../../wiki).

## 🚀 Como executar

Pré-requisito: **Python 3.10 ou superior**.

**Windows (mais fácil):** dê dois cliques em `iniciar.bat`.

**Qualquer sistema (terminal):**

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    |    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Acesse **http://localhost:5000**. Na primeira execução o banco `instance/udicapas.db` é criado com dados de demonstração.

| Perfil | E-mail | Senha |
|---|---|---|
| Gerente (acesso total) | `gerente@udicapas.com` | `udicapas123` |
| Vendedor (vendas, produtos, clientes) | `vendedor@udicapas.com` | `udicapas123` |

> Para recomeçar do zero, apague a pasta `instance/`.

## 🧪 Testes automatizados

```bash
python -m unittest discover -s tests -v
```

28 testes cobrindo regras de negócio (domínio), serviços com banco em memória e as rotas web.

## 🏗️ Arquitetura (resumo)

Arquitetura **em camadas / MVC Web** com backend **orientado a objetos**:

```
app/
├── controllers/   → Controladores Flask (recebem as requisições HTTP)     [Controller]
├── templates/     → Páginas HTML (Jinja2) + static/ (CSS e JavaScript)      [View]
├── services/      → Regras de aplicação (AuthService, VendaService, ...)    [Model]
├── domain/        → Entidades e regras de negócio (Produto, Venda, ...)     [Model]
├── repositories/  → Interfaces + implementações SQLite (acesso a dados)     [Dados]
└── container.py   → Raiz de composição (injeção de dependências)
```

Detalhes, diagramas UML e princípios de projeto aplicados: [Wiki › Análise e Projeto](../../wiki/Análise-e-Projeto).

## 🛠️ Tecnologias

Python 3 · Flask · SQLite · HTML5 · CSS3 · JavaScript (sem frameworks) · unittest · Jira (gestão Scrum) · GitHub

## 👥 Equipe

| Integrante | Papel |
|---|---|
| Felipe Santana Moraes (12511BSI236) | Product Owner + Scrum Master + Desenvolvedor (trabalho individual) |

Profa. Fabíola S. F. Pereira — Processos de Desenvolvimento de Software — UFU
