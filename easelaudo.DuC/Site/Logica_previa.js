// Logica_previa.js
function renderPrevia() {
  function sync(pvId, formId) {
    const pv = document.getElementById(pvId);
    const fm = document.getElementById(formId);
    if (pv && fm) pv.value = fm.value;
  }
  // Laudo num no cabeçalho
  const lnum = document.getElementById('laudo_num');
  const pvln = document.getElementById('pv-laudo-num');
  if (lnum && pvln) pvln.textContent = lnum.value || '—';

  sync('pv-data',     'data_emissao');
  sync('pv-os',       'ordem_servico');
  sync('pv-tecnico',  'tecnico');
  sync('pv-cliente',  'cliente_nome');
  sync('pv-cnpj',     'cliente_cnpj');
  sync('pv-serie',    'num_serie');
  sync('pv-freq',     'frequencia');
  sync('pv-trabalho', 'trabalho');
  sync('pv-defeito',  'defeito');
  sync('pv-pericia',  'pericia');
  sync('pv-conclusao','conclusao');

  // Fotos
  const cont = document.getElementById('pv-fotos');
  if (cont) {
    cont.innerHTML = '';
    fotos.forEach(f => {
      const img = document.createElement('img');
      img.src = f.src; img.style.cssText = 'width:100%;border-radius:4px;margin-bottom:6px';
      cont.appendChild(img);
    });
  }
}

// Sincroniza prévia → formulário (bidirecional)
function pvSync(pvId, formId) {
  const pv = document.getElementById(pvId);
  const fm = document.getElementById(formId);
  if (pv && fm) fm.value = pv.value;
  // Atualiza laudo num no cabeçalho se mudou laudo_num
  if (formId === 'laudo_num') {
    const pvln = document.getElementById('pv-laudo-num');
    if (pvln) pvln.textContent = pv.value || '—';
  }
}

function limparForm() {
  if (!confirm('Limpar todos os campos?')) return;
  ['os','cliente_nome','cliente_cnpj','num_serie','frequencia','trabalho',
   'defeito','pericia','conclusao'].forEach(id => document.getElementById(id).value='');
  document.getElementById('tecnico').value='';
  fotos=[]; renderFotos();
  carregarProximo();
  document.getElementById('data_emissao').value = new Date().toISOString().split('T')[0];
}
