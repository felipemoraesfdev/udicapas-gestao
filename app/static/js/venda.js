// Tela "Nova venda": busca dinâmica de produtos + carrinho (frontend em JavaScript puro).
// O desconto NÃO é calculado aqui "na mão": o fator vem do backend (data-fator),
// que é a fonte única dessa regra (princípio DRY).
(function () {
  const busca = document.getElementById("busca");
  const resultados = document.getElementById("resultados");
  const carrinhoEl = document.getElementById("carrinho");
  const formaEl = document.getElementById("forma_pagamento");
  const finalizar = document.getElementById("finalizar");
  const itensInput = document.getElementById("itens");
  const carrinho = new Map(); // produto_id -> {produto, quantidade}

  const brl = (v) => v.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
  const escapar = (t) => String(t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  let temporizador;
  busca.addEventListener("input", () => {
    clearTimeout(temporizador);
    temporizador = setTimeout(pesquisar, 200);
  });

  async function pesquisar() {
    const resp = await fetch(`${window.URL_BUSCA}?q=${encodeURIComponent(busca.value)}`);
    const produtos = await resp.json();
    resultados.innerHTML = produtos.length
      ? produtos.map((p) => `
        <div class="resultado" data-id="${p.id}">
          <div><b>${escapar(p.nome)}</b><div class="muted">${escapar(p.modelo || "")} · ${escapar(p.categoria)} · ${p.estoque} em estoque</div></div>
          <div style="text-align:right"><b>${brl(p.preco)}</b><div class="muted">+ adicionar</div></div>
        </div>`).join("")
      : `<div class="resultado muted">Nenhum produto disponível encontrado.</div>`;
    resultados.querySelectorAll(".resultado[data-id]").forEach((el) => {
      const produto = produtos.find((p) => p.id === Number(el.dataset.id));
      el.addEventListener("click", () => adicionar(produto));
    });
  }

  function adicionar(produto) {
    const atual = carrinho.get(produto.id);
    const qtd = (atual ? atual.quantidade : 0) + 1;
    if (qtd > produto.estoque) { alertaCurto(`Só há ${produto.estoque} un. de "${produto.nome}"`); return; }
    carrinho.set(produto.id, { produto, quantidade: qtd });
    desenhar();
  }

  function alertaCurto(msg) {
    const div = document.createElement("div");
    div.className = "flash erro"; div.textContent = msg;
    carrinhoEl.prepend(div); setTimeout(() => div.remove(), 2500);
  }

  function desenhar() {
    if (!carrinho.size) {
      carrinhoEl.innerHTML = `<div class="carrinho-vazio">Carrinho vazio</div>`;
    } else {
      carrinhoEl.innerHTML = `<table class="tabela">
        <tr><th>Produto</th><th class="num">Qtd.</th><th class="num">Subtotal</th><th></th></tr>
        ${[...carrinho.values()].map(({ produto, quantidade }) => `
          <tr><td>${escapar(produto.nome)}<div class="muted">${escapar(produto.modelo || "")} · ${brl(produto.preco)}</div></td>
          <td class="num"><input class="qtd" type="number" min="1" max="${produto.estoque}" value="${quantidade}" data-id="${produto.id}"></td>
          <td class="num">${brl(produto.preco * quantidade)}</td>
          <td class="num"><button type="button" class="btn perigo peq" data-remover="${produto.id}">✕</button></td></tr>`).join("")}
      </table>`;
      carrinhoEl.querySelectorAll("input.qtd").forEach((inp) => inp.addEventListener("change", () => {
        const item = carrinho.get(Number(inp.dataset.id));
        item.quantidade = Math.max(1, Math.min(Number(inp.value) || 1, item.produto.estoque));
        desenhar();
      }));
      carrinhoEl.querySelectorAll("[data-remover]").forEach((b) => b.addEventListener("click", () => {
        carrinho.delete(Number(b.dataset.remover)); desenhar();
      }));
    }
    recalcular();
  }

  function recalcular() {
    const subtotal = [...carrinho.values()].reduce((s, i) => s + i.produto.preco * i.quantidade, 0);
    const fator = Number(formaEl.selectedOptions[0].dataset.fator || 1);
    const total = Math.round(subtotal * fator * 100) / 100;
    document.getElementById("subtotal").textContent = brl(subtotal);
    document.getElementById("desconto").textContent = brl(subtotal - total);
    document.getElementById("total").textContent = brl(total);
    finalizar.disabled = carrinho.size === 0;
    itensInput.value = JSON.stringify([...carrinho.values()].map((i) => ({ produto_id: i.produto.id, quantidade: i.quantidade })));
  }

  formaEl.addEventListener("change", recalcular);
  pesquisar();
})();
