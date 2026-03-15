// Logica_mascaras.js
function maskLaudo(e) {
  let v = e.target.value.replace(/\D/g,'').slice(0,4);
  if (v.length === 4) v += '/' + new Date().getFullYear().toString().slice(-2);
  e.target.value = v;
}

function maskData(e) {
  let v = e.target.value.replace(/\D/g,'').slice(0,8);
  if (v.length > 4) v = v.slice(0,2) + '/' + v.slice(2,4) + '/' + v.slice(4);
  else if (v.length > 2) v = v.slice(0,2) + '/' + v.slice(2);
  e.target.value = v;
}

function maskCNPJ(e) {
  let v = e.target.value.replace(/\D/g,'').slice(0,14);
  if (v.length > 12) v = v.slice(0,12) + '-' + v.slice(12);
  if (v.length > 8)  v = v.slice(0,8)  + '/' + v.slice(8);
  if (v.length > 5)  v = v.slice(0,5)  + '.' + v.slice(5);
  if (v.length > 2)  v = v.slice(0,2)  + '.' + v.slice(2);
  e.target.value = v;
}

function maskOS(e) {
  e.target.value = e.target.value.replace(/\D/g,'').slice(0,4);
}

// Aplica máscaras após carregar
function aplicarMascaras() {
  const l = document.getElementById('laudo_num');
  if (l) l.addEventListener('input', maskLaudo);
  const d = document.getElementById('data_emissao');
  if (d) d.addEventListener('input', maskData);
  const c = document.getElementById('cliente_cnpj');
  if (c) c.addEventListener('input', maskCNPJ);
  const o = document.getElementById('ordem_servico');
  if (o) o.addEventListener('input', maskOS);
}
