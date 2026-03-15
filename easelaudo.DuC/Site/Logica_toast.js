// Logica_toast.js
function toast(msg, isErr=false) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = 'show' + (isErr?' err':'');
  clearTimeout(t._t);
  t._t = setTimeout(() => t.className='', 3200);
}
