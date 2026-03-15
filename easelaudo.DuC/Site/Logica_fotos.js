// Logica_fotos.js
function adicionarFotos(files) {
  Array.from(files).forEach(f => {
    if (!f.type.startsWith('image/')) return;
    const reader = new FileReader();
    reader.onload = e => {
      fotos.push({src:e.target.result, nome:f.name});
      renderFotos();
    };
    reader.readAsDataURL(f);
  });
}

function renderFotos() {
  document.getElementById('img-grid').innerHTML = fotos.map((f,i) => `
    <div class="img-card">
      <div class="img-preview">
        <img src="${f.src}">
        <div class="img-num">#${i+1}</div>
      </div>
      <div class="img-foot">
        <div class="img-name">${f.nome}</div>
        <div class="img-tools">
          <div class="img-tool" onclick="moverFoto(${i},-1)">↑</div>
          <div class="img-tool" onclick="moverFoto(${i},1)">↓</div>
          <div class="img-tool del" onclick="removerFoto(${i})">✕</div>
        </div>
      </div>
    </div>`).join('');
  const b = document.getElementById('foto-badge');
  b.textContent = fotos.length;
  b.style.display = fotos.length ? 'inline' : 'none';
}

function moverFoto(i,d) {
  const n=i+d; if(n<0||n>=fotos.length) return;
  [fotos[i],fotos[n]]=[fotos[n],fotos[i]]; renderFotos();
}
function removerFoto(i) { fotos.splice(i,1); renderFotos(); }
