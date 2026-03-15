// Logica_sistema.js
async function carregarSistema() {
  const d = await api('/api/sistema');
  document.getElementById('pc-label').textContent = 'PC: ' + d.hostname;
  // Auto-seleciona técnico após carregar
  window._hostname = d.hostname;
}

async function carregarProximo() {
  const d = await api('/api/laudo/proximo');
  document.getElementById('laudo_num').value = d.proximo;
  atualizarDisplay();
}

function atualizarDisplay() {
  const num = document.getElementById('laudo_num').value || '—';
  const ano = new Date().getFullYear().toString().slice(-2);
  document.getElementById('laudo-display').textContent = num + '/' + ano;
}
