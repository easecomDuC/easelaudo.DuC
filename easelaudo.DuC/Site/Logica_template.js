// Logica_template.js
async function verificarTemplate() {
  const d = await api('/api/template/status');
  const btn = document.getElementById('tpl-btn');
  const lbl = document.getElementById('tpl-label');
  if (d.exists) {
    btn.className = 'sb-tpl ok';
    lbl.textContent = 'Documento_parametrizado.doc ✓';
  } else {
    btn.className = 'sb-tpl err';
    lbl.textContent = 'Selecione o template';
  }
}


async function carregarTecnicos() {
  const d = await api('/api/tecnicos');
  tecnicos = d.tecnicos || [];
  // Auto-preenche pelo hostname
  if (window._hostname) {
    const match = tecnicos.find(t => t.pc && t.pc.toLowerCase() === window._hostname.toLowerCase());
    if (match) document.getElementById('tecnico').value = match.nome;
  }
  renderTecnicosList();
}

function salvarTecnicoAtual() {
  // Salva o técnico digitado vinculado ao hostname do PC
  const nome = document.getElementById('tecnico').value.trim();
  if (!nome || !window._hostname) return;
  const idx = tecnicos.findIndex(t => t.pc && t.pc.toLowerCase() === window._hostname.toLowerCase());
  if (idx >= 0) {
    if (tecnicos[idx].nome === nome) return; // nada mudou
    tecnicos[idx].nome = nome;
  } else {
    tecnicos.push({nome, pc: window._hostname});
  }
  api('/api/tecnicos', {method:'POST', body:JSON.stringify({tecnicos})});
}

function renderTecnicosList() {
  document.getElementById('lista-tecnicos').innerHTML = tecnicos.map((t,i) => `
    <div class="mem-item">
      <div class="mem-item-info">
        <div class="mem-item-name">${t.nome}</div>
        <div class="mem-item-sub">${t.pc ? '💻 '+t.pc : 'PC não vinculado'}</div>
      </div>
      <button class="btn-sm" style="background:#7f1d1d;color:#fca5a5;border:none;cursor:pointer;border-radius:5px;padding:4px 10px" onclick="removerTecnico(${i})">✕</button>
    </div>`).join('');
}

function adicionarTecnico() {
  const nome = document.getElementById('tec-nome').value.trim();
  const pc   = document.getElementById('tec-pc').value.trim();
  if (!nome) return;
  tecnicos.push({nome, pc});
  document.getElementById('tec-nome').value = '';
  document.getElementById('tec-pc').value = '';
  renderTecnicosList();
}

function removerTecnico(i) { tecnicos.splice(i,1); renderTecnicosList(); }

async function salvarTecnicos() {
  await api('/api/tecnicos', {method:'POST', body:JSON.stringify({tecnicos})});
  renderTecnicosSelect();
  fecharModal('m-tecnicos');
  toast('Técnicos salvos!');
}
