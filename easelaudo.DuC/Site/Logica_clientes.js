// Logica_clientes.js
async function carregarClientes() {
  const d = await api('/api/clientes');
  clientes = d.clientes || [];
  renderClientesList();
}

function renderClientesList() {
  document.getElementById('lista-clientes').innerHTML = clientes.map((c,i) => `
    <div class="mem-item">
      <div class="mem-item-info">
        <div class="mem-item-name">${c.nome}</div>
        <div class="mem-item-sub">${c.cnpj||''}</div>
      </div>
      <button class="btn-sm" style="background:#7f1d1d;color:#fca5a5;border:none;cursor:pointer;border-radius:5px;padding:4px 10px" onclick="removerCliente(${i})">✕</button>
    </div>`).join('');
}

function adicionarCliente() {
  const nome = document.getElementById('cli-nome').value.trim();
  const cnpj = document.getElementById('cli-cnpj').value.trim();
  if (!nome) return;
  clientes.push({nome, cnpj});
  document.getElementById('cli-nome').value = '';
  document.getElementById('cli-cnpj').value = '';
  renderClientesList();
}

function removerCliente(i) { clientes.splice(i,1); renderClientesList(); }

async function salvarClientes() {
  await api('/api/clientes', {method:'POST', body:JSON.stringify({clientes})});
  fecharModal('m-clientes');
  toast('Clientes salvos!');
}
