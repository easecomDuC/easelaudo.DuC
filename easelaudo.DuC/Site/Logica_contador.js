// Logica_contador.js
function updateCounter(id, max) {
  const el = document.getElementById(id);
  const counter = document.getElementById('counter-' + id);
  if (!el || !counter) return;
  const len = el.value.length;
  counter.textContent = (max - len);
  counter.className = 'char-counter' + (len > max * 0.9 ? ' warn' : '');
}


async function uploadTemplate(input) {
  if (!input.files || !input.files[0]) return;
  const file = input.files[0];
  const reader = new FileReader();
  reader.onload = async function(e) {
    const b64 = e.target.result.split(',')[1];
    const r = await api('/api/template/upload', {method:'POST', body: JSON.stringify({data: b64, nome: file.name})});
    if (r && r.ok) {
      document.getElementById('tpl-btn').className = 'sb-tpl ok';
      document.getElementById('tpl-label').textContent = file.name + ' ✓';
    }
  };
  reader.readAsDataURL(file);
}
