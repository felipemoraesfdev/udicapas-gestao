# Conclusão

## Lições aprendidas

**Processo**

- **Planejar em sprints curtos obriga a priorizar.** Com datas fixas, ficou claro que não daria para fazer
  tudo; o backlog priorizado mostrou o que cortar (US10 e US11) sem prejudicar o essencial.
- **Quebrar histórias em tarefas pequenas melhora a estimativa.** Tarefas de 1–3 pontos foram estimadas com
  segurança; as de 5 pontos (venda transacional, carrinho em JS, indicadores do painel) foram as que mais
  exigiram conversa no planning.
- **Critérios de aceitação evitam retrabalho.** Escrever o "verso do cartão" antes de codificar fez a review
  ser uma conferência objetiva, e não uma discussão de opinião.
- **O PO conhecer o domínio faz diferença.** Detalhes como "buscar pelo modelo do celular" e "desconto no Pix"
  vieram da realidade da loja, não de suposições do time.
- **O Jira só ajuda se estiver atualizado.** O board só reflete a verdade quando cada um move a sua tarefa
  no mesmo dia.

**Desenvolvimento**

- **Camadas + interfaces tornaram os testes fáceis:** os serviços rodam com SQLite em memória, sem servidor.
- **Regras de negócio no domínio** (ex.: `Produto.remover_estoque`) impediram bugs como vender sem estoque,
  independentemente da tela.
- **Princípios de projeto na prática:** Aberto/Fechado nas formas de pagamento, DRY no desconto do Pix,
  ocultamento de informação no estoque.

## Dificuldades encontradas

- **Conciliar o calendário** dos sprints com provas e outras disciplinas.
- **Aprender o Jira** (subtarefas, story points, iniciar/concluir sprint, relatórios).
- **Garantir que a venda fosse "tudo ou nada"** quando um dos itens não tem estoque.
- **Manter a documentação junto com o código** — a Wiki foi sendo escrita ao longo dos sprints.
- **Fazer um trabalho em equipe sozinho:** acumular PO, Scrum Master e desenvolvedor exige disciplina para não
  "pular" cerimônias (planning, review, retrospectiva) só porque não há ninguém para cobrar.
- **Diagramas legíveis:** o diagrama de classes ficou grande e os rótulos das setas se sobrepunham; foi preciso
  reorganizar as classes por camada até a figura ficar clara.
- **Dados de exemplo realistas:** o painel só faz sentido com histórico; criar vendas de demonstração
  determinísticas (sempre iguais, e nunca com data no futuro) deu mais trabalho do que parecia.
- **Gravar o Jira depois dos fatos:** como o board foi montado na entrega tardia autorizada, as datas do burndown
  refletem o dia real em que as tarefas foram movidas — registrei isso com transparência.

## Trabalhos futuros

- Cadastro de fornecedores (US10) e exportação de vendas em planilha (US11).
- Leitura de código de barras na venda.
- Publicar em nuvem para acesso pelo celular fora da loja.
