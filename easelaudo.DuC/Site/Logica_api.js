// Logica_api.js
const api = async (url, opts={}) => {
  const r = await fetch(url, {headers:{'Content-Type':'application/json'}, ...opts});
  return r.json();
};
