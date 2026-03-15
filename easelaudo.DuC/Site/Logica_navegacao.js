// Logica_navegação.js
function navTo(p) {
  document.querySelectorAll('.page').forEach(el => el.classList.remove('active'));
  document.getElementById('page-'+p).classList.add('active');
  ['dados','fotos','previa'].forEach(n => {
    document.getElementById('nav-'+n).classList.toggle('active', n===p);
  });
  if (p==='previa') renderPrevia();
}
