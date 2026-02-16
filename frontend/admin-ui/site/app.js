async function admin(path, opts={}) {
  const r = await fetch(`/admin-api${path}`, { ...opts, headers: { 'Content-Type':'application/json', ...(opts.headers||{}) } });
  const txt = await r.text();
  let body;
  try { body = JSON.parse(txt); } catch { body = { raw: txt }; }
  return { status: r.status, body };
}
const out = (id, obj) => document.getElementById(id).textContent = JSON.stringify(obj, null, 2);

async function refreshList() {
  const r = await admin('/experiments');
  const sel = document.getElementById('expSel');
  sel.innerHTML = '';
  (r.body.experiments || []).forEach(e => {
    const o = document.createElement('option');
    o.value = e; o.textContent = e;
    sel.appendChild(o);
  });
  out('expOut', r);
}

document.getElementById('listExp').onclick = refreshList;

document.getElementById('runExp').onclick = async () => {
  const exp = document.getElementById('expSel').value;
  const duration = Number(document.getElementById('dur').value || 30);
  out('expOut', await admin('/experiments/run', { method:'POST', body: JSON.stringify({ experiment: exp, args: { duration } }) }));
};

document.getElementById('stopExp').onclick = async () => out('expOut', await admin('/experiments/stop', { method:'POST' }));

document.getElementById('stackUp').onclick = async () => out('stackOut', await admin('/stack/up', { method:'POST' }));
document.getElementById('stackDown').onclick = async () => out('stackOut', await admin('/stack/down', { method:'POST' }));
document.getElementById('stackPs').onclick = async () => out('stackOut', await admin('/stack/ps'));
document.getElementById('cleanAll').onclick = async () => out('stackOut', await admin('/stack/clean-all', { method:'POST' }));

refreshList();
