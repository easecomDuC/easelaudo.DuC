// Logica_buscar_laudo.js
async function buscarLaudo() {
  const q = document.getElementById('busca-input').value.trim(); if (!q) return;
  const d = await api('/api/buscar', {method:'POST', body:JSON.stringify({q})});
  if (d.found) {
    const l = d.laudo;
    if (l.dia && l.mes && l.ano)
      document.getElementById('data_emissao').value = `${l.ano}-${l.mes}-${l.dia}`;
    const campos = {
      laudo_num:'laudo_num', ordem_servico:'os', cliente_nome:'cliente_nome',
      cliente_cnpj:'cliente_cnpj', num_serie:'num_serie', frequencia:'frequencia',
      trabalho:'trabalho', defeito:'defeito', pericia:'pericia', conclusao:'conclusao'
    };
    Object.entries(campos).forEach(([key,id]) => {
      if (l[key] !== undefined) document.getElementById(id).value = l[key];
    });
    if (l.tecnico) document.getElementById('tecnico').value = l.tecnico;
    atualizarDisplay();
    toast('Laudo carregado!');
    navTo('dados');
  } else {
    toast('Não encontrado: ' + q, true);
  }
}
