// Logica_autocomplete_diagnóstico.js
const CAMPOS_DIAG = ['trabalho','defeito','pericia','conclusao'];

function sugerirDiagnostico(campoAtivo) {
  // Pega valores preenchidos nos outros campos
  const vals = {};
  CAMPOS_DIAG.forEach(c => {
    const el = document.getElementById(c);
    if (el) vals[c] = el.value.trim();
  });

  // Se o campo ativo já tem conteúdo, não sugere
  if (vals[campoAtivo]) { fecharAcDiag(); return; }

  // Busca na memória de defeitos conjuntos que tenham os valores preenchidos
  const sugestoes = [];
  (defeitos || []).forEach(d => {
    if (!d.trabalho && !d.defeito && !d.pericia && !d.conclusao) return;
    // Verifica se os campos preenchidos batem com esse registro
    let bate = false;
    CAMPOS_DIAG.forEach(c => {
      if (c !== campoAtivo && vals[c] && d[c] && d[c].toLowerCase().includes(vals[c].toLowerCase())) {
        bate = true;
      }
    });
    // Se nenhum campo preenchido ainda, mostra todos
    const algumPreenchido = CAMPOS_DIAG.some(c => c !== campoAtivo && vals[c]);
    if (!algumPreenchido || bate) {
      const sug = d[campoAtivo];
      if (sug && !sugestoes.includes(sug)) sugestoes.push(sug);
    }
  });

  if (!sugestoes.length) { fecharAcDiag(); return; }

  const list = document.getElementById('ac-diag-' + campoAtivo);
  if (!list) return;
  list.innerHTML = '';
  sugestoes.forEach(s => {
    const it = document.createElement('div');
    it.className = 'ac-item';
    it.textContent = s;
    it.onmousedown = () => {
      document.getElementById(campoAtivo).value = s;
      fecharAcDiag();
    };
    list.appendChild(it);
  });
  list.style.display = 'block';
}

function fecharAcDiag() {
  document.querySelectorAll('[id^="ac-diag-"]').forEach(el => el.style.display = 'none');
}

// Salva conjunto diagnóstico na memória ao gerar
function salvarDiagnostico() {
  const novo = {};
  CAMPOS_DIAG.forEach(c => {
    const el = document.getElementById(c);
    novo[c] = el ? el.value.trim() : '';
  });
  if (!novo.trabalho && !novo.defeito && !novo.pericia && !novo.conclusao) return;

  // Evita duplicata exata
  const existe = (defeitos||[]).some(d =>
    CAMPOS_DIAG.every(c => d[c] === novo[c])
  );
  if (existe) return;

  defeitos = defeitos || [];
  defeitos.push(novo);
  api('/api/defeitos', {method:'POST', body: JSON.stringify({defeitos})});
}
