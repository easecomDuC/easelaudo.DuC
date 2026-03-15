// Logica_tecnicos.js
async function carregarTecnicos() {
  const d = await api('/api/tecnicos');
  tecnicos = d.tecnicos || [];
  if (window._hostname) {
    const match = tecnicos.find(t => t.pc && t.pc.toLowerCase() === window._hostname.toLowerCase());
    if (match) document.getElementById('tecnico').value = match.nome;
  }
  renderTecnicosList();
}

function salvarTecnicoAtual() {
  const nome = document.getElementById('tecnico').value.trim();
  if (!nome || !window._hostname) return;
  const idx = tecnicos.findIndex(t => t.pc && t.pc.toLowerCase() === window._hostname.toLowerCase());
  if (idx >= 0) {
    if (tecnicos[idx].nome === nome) return;
    tecnicos[idx].nome = nome;
  } else {
    tecnicos.push({nome, pc: window._hostname});
  }
  api('/api/tecnicos', {method:'POST', body:JSON.stringify({tecnicos})});
}

function renderTecnicosList() {
  const ul = document.getElementById('list-tecnicos');
  if (!ul) return;
  ul.innerHTML = tecnicos.map((t,i) =>
    `<div class="list-item"><span>${t.nome}${t.pc?' <small>('+t.pc+')</small>':''}</span><button onclick="removerTecnico(${i})">×</button></div>`
  ).join('');
}

function adicionarTecnico() {
  const inp = document.getElementById('new-tecnico');
  if (!inp || !inp.value.trim()) return;
  tecnicos.push({nome: inp.value.trim(), pc:''});
  inp.value = '';
  renderTecnicosList();
}

function removerTecnico(i) { tecnicos.splice(i,1); renderTecnicosList(); }

async function salvarTecnicos() {
  await api('/api/tecnicos', {method:'POST', body: JSON.stringify({tecnicos})});
  fecharModal('m-tecnicos');
}
