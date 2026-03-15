// Logica_inicializacao.js
window.onload = async () => {
  document.getElementById('data_emissao').value = new Date().toISOString().split('T')[0];
  await Promise.all([carregarSistema(), carregarTecnicos(), carregarDefeitos(), carregarClientes(), carregarProximo()]);
  verificarTemplate();
};
