// Logica_autocomplete_defeito.js
function selecionarDefeito(nome) {
  const d = defeitos.find(x => x.nome === nome); if (!d) return;
    document.getElementById('trabalho').value      = d.trabalho  || '';
  document.getElementById('defeito').value       = d.defeito   || '';
  document.getElementById('pericia').value       = d.pericia   || '';
  document.getElementById('conclusao').value     = d.conclusao || '';
  fecharAc();
}

function fecharAc() {
  document.querySelectorAll('.ac-list').forEach(el => el.classList.remove('open'));
}

function esc(s) { return (s||'').replace(/'/g,"\'"); }
