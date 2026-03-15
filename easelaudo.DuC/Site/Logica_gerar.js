// Logica_gerar.js
async function gerarLaudo() {
  const dt  = document.getElementById('data_emissao').value;
  const [y,m,d] = dt ? dt.split('-') : ['','',''];
  const dados = {
    laudo_num:     document.getElementById('laudo_num').value,
    ano: y, mes: m, dia: d,
    ordem_servico: document.getElementById('os').value,
    cliente_nome:  document.getElementById('cliente_nome').value,
    cliente_cnpj:  document.getElementById('cliente_cnpj').value,
    tecnico:       document.getElementById('tecnico').value,
    num_serie:     document.getElementById('num_serie').value,
    frequencia:    document.getElementById('frequencia').value,
    trabalho:      document.getElementById('trabalho').value,
    defeito:       document.getElementById('defeito').value,
    pericia:       document.getElementById('pericia').value,
    conclusao:     document.getElementById('conclusao').value,
  };

  // Converte fotos para PNG b64
  const imagens = await Promise.all(fotos.map(f => new Promise(res => {
    const img = new Image();
    img.onload = () => {
      const c = document.createElement('canvas');
      c.width=img.naturalWidth; c.height=img.naturalHeight;
      c.getContext('2d').drawImage(img,0,0);
      res(c.toDataURL('image/png').split(',')[1]);
    };
    img.src = f.src;
  })));

  salvarTecnicoAtual();
  salvarDiagnostico();
  toast('Gerando...');
  const r = await api('/api/gerar', {method:'POST', body:JSON.stringify({dados, imagens})});
  if (r.ok) {
    toast('✅ Salvo: ' + r.arquivo);
    setTimeout(() => { window.location.href = r.mailto; }, 1000);
  } else {
    toast('Erro: ' + r.error, true);
    console.error(r.trace);
  }
}
