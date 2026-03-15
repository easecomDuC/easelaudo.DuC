// Logica_autocomplete_cliente.js
function acCliente(tipo) {
  const q = document.getElementById(tipo==='nome'?'cliente_nome':'cliente_cnpj').value.trim().toLowerCase();
  const listId = tipo==='nome'?'ac-nome':'ac-cnpj';
  fecharAc();
  if (!q) return;
  const matches = clientes.filter(c => tipo==='nome'
    ? c.nome.toLowerCase().includes(q)
    : (c.cnpj||'').includes(q)
  ).slice(0,8);
  if (!matches.length) return;
  const list = document.getElementById(listId);
  list.innerHTML = matches.map(c => `
    <div class="ac-item" onmousedown="selecionarCliente('${esc(c.nome)}','${esc(c.cnpj||'')}')">
      ${tipo==='nome'?c.nome:c.cnpj}
      <small>${tipo==='nome'?c.cnpj:c.nome}</small>
    </div>`).join('');
  list.classList.add('open');
}

function selecionarCliente(nome,cnpj) {
  document.getElementById('cliente_nome').value = nome;
  document.getElementById('cliente_cnpj').value = cnpj;
  fecharAc();
}
