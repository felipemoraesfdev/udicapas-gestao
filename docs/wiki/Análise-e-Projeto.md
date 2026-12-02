# Análise e Projeto do Software

## Projeto arquitetural

O sistema é um **monólito web** organizado em **camadas**, seguindo o padrão **MVC Web**
(o mesmo estilo de frameworks como Django, Rails e Spring):

![Arquitetura](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/arquitetura.png)

| Camada | Pacote | Responsabilidade |
|---|---|---|
| **Visão** | `app/templates`, `app/static` | páginas HTML (Jinja2), CSS único e JavaScript do carrinho |
| **Controle** | `app/controllers` | recebe requisições HTTP, verifica login/perfil, chama os serviços e escolhe a página de resposta |
| **Modelo — serviços** | `app/services` | casos de uso da aplicação (registrar venda, entrada de estoque, painel…) |
| **Modelo — domínio** | `app/domain` | entidades orientadas a objetos e regras de negócio (ex.: não vender sem estoque) |
| **Dados** | `app/repositories` | interfaces de repositório + implementação SQLite |

**Por que monólito e não microsserviços?** Como visto na disciplina, a recomendação é **começar com um
monólito** e migrar só se surgirem problemas de escalabilidade ou de releases. Uma loja tem poucos usuários
simultâneos; microsserviços trariam complexidade (rede, latência, transações distribuídas) sem benefício.

**Por que camadas?** Cada camada só conversa com a de baixo, o que facilita entender, testar
(os serviços são testados com banco em memória) e trocar partes (ex.: trocar SQLite por PostgreSQL mexe só em
`repositories`).

## Projeto de componentes

![Componentes](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/componentes.png)

| Componente | Classes principais | Histórias |
|---|---|---|
| Autenticação | `AuthService`, `Usuario`, `Perfil` | US01 |
| Catálogo de produtos | `ProdutoService`, `Produto`, `Categoria` | US02, US03 |
| Estoque | `EstoqueService`, `Movimentacao` | US04, US06 |
| Vendas | `VendaService`, `Venda`, `ItemVenda`, `FormaPagamento` | US05, US09 |
| Clientes | `ClienteService`, `Cliente` | US07 |
| Painel | `DashboardService`, `ResumoDashboard` | US08 |
| Persistência | `Repositorio*` (interfaces), `*RepositorioSQLite`, `Database` | todas |

### Diagrama de pacotes

![Pacotes](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/pacotes.png)

### Diagrama de classes (domínio)

![Classes](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/classes.png)

### Diagrama de sequência — registrar venda (US05)

![Sequência](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/sequencia.png)

### Diagrama de atividades — processo de venda no balcão

Modela o **processo de negócio** (e não a navegação entre telas), como recomendado para diagramas de atividades.

![Atividades](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/atividades.png)

### Diagrama de implantação

![Implantação](https://raw.githubusercontent.com/felipemoraesfdev/udicapas-gestao/main/docs/img/implantacao.png)

## Sketches

Durante o **Sprint 3**, antes de codificar a tela de nova venda, o time desenhou um *sketch* do diagrama de
sequência acima no quadro, para decidir **onde** validar o estoque. A conversa levou à decisão de validar
**todos os itens em memória antes de gravar** — assim, se o 2º item não tiver estoque, nada é salvo
(RNF03 — integridade). É o uso de UML como **sketch** em engenharia avante, como estudado na disciplina.

## Propriedades e princípios de projeto

**Integridade conceitual** — toda a interface usa **um único CSS**, as tabelas têm o mesmo layout, valores
sempre em `R$ 0,00` (um único filtro `brl`), e todas as regras de negócio lançam a mesma família de
exceções (`RegraDeNegocioError`), tratadas num único ponto que mostra a mensagem ao usuário.

**Ocultamento de informação** — a quantidade em estoque é privada; ninguém faz `produto.quantidade = 10`.
Ela só muda por métodos que validam a regra:

```python
class Produto:
    _quantidade: int = 0

    @property
    def quantidade(self) -> int:          # leitura liberada
        return self._quantidade

    def remover_estoque(self, quantidade: int) -> None:
        if quantidade > self._quantidade:
            raise EstoqueInsuficienteError(...)
        self._quantidade -= quantidade
```

**Coesão / Responsabilidade Única** — controllers só tratam HTTP; serviços só regras de aplicação;
repositórios só SQL. Ex.: `VendasController.nova()` não sabe nada de SQL nem de desconto.

**Acoplamento aceitável + Inversão de Dependências ("prefira interfaces a classes")** — os serviços
dependem de **interfaces** (`RepositorioProdutos`), e só o `container.py` conhece a classe concreta:

```python
class VendaService:
    def __init__(self, vendas: RepositorioVendas, produtos: RepositorioProdutos, ...):
        ...

# container.py — raiz de composição (único lugar que conhece o SQLite)
produtos = ProdutoRepositorioSQLite(db)
self.vendas = VendaService(vendas, produtos, clientes, self.estoque)
```

**Aberto/Fechado + Liskov** — `Venda` usa a abstração `FormaPagamento`. Criar "Crediário" é só criar
uma nova subclasse, sem alterar `Venda`. Todas as subclasses respeitam o mesmo contrato de
`calcular_total` (há um teste que verifica isso para todas):

```python
class FormaPagamento(ABC):
    @abstractmethod
    def calcular_total(self, subtotal: float) -> float: ...

class Pix(FormaPagamento):
    def calcular_total(self, subtotal):
        return round(subtotal * 0.95, 2)   # 5% de desconto
```

**Prefira composição a herança** — em vez de criar subclasses `Capinha`, `Pelicula`, `Smartwatch`
(que não têm comportamento diferente), `Produto` **possui** uma `Categoria`.

**Segregação de interfaces** — um repositório pequeno por entidade, em vez de uma interface "faz-tudo".

**DRY** — o desconto do Pix existe em **um único lugar** (backend). O JavaScript do carrinho recebe o fator
pronto (`data-fator`) em vez de repetir a regra. Os decoradores `@login_obrigatorio` e `@somente_gerente`
evitam repetir a verificação de acesso em cada rota.

**Demeter** — os templates recebem dados prontos (`venda.nome_cliente`) em vez de cadeias como
`venda.get_cliente().get_nome()`.
