const out = (id, obj) => {
  document.getElementById(id).textContent =
    typeof obj === 'string' ? obj : JSON.stringify(obj, null, 2);
};

async function api(path, opts={}) {
  const res = await fetch(`/api${path}`, { ...opts, headers: { 'Content-Type': 'application/json', ...(opts.headers||{}) } });
  const txt = await res.text();
  let body;
  try { body = JSON.parse(txt); } catch { body = txt; }
  return { status: res.status, body };
}

async function refresh() {
  try {
    const r = await api('/healthz');
    const ok = r.status === 200;
    document.getElementById('statusLine').innerHTML = ok ? '<span class="ok">OK</span>' : '<span class="bad">DEGRADED</span>';
    out('statusJson', r);
  } catch (e) {
    document.getElementById('statusLine').innerHTML = '<span class="bad">DOWN</span>';
    out('statusJson', String(e));
  }
}

document.getElementById('btnCreate').onclick = async () => out('actionOut', await api('/orders', { method:'POST', body: JSON.stringify({ item:'widget', qty: 1 }) }));
document.getElementById('btnInventory').onclick = async () => out('actionOut', await api('/inventory'));
document.getElementById('btnFault20').onclick = async () => out('actionOut', await api('/admin/faults', { method:'POST', body: JSON.stringify({ mode:'error_20pct', target_route:'/orders' }) }));
document.getElementById('btnFaultOff').onclick = async () => out('actionOut', await api('/admin/faults', { method:'POST', body: JSON.stringify({ mode:'off', target_route:'/orders' }) }));

setInterval(refresh, 2000);
refresh();
