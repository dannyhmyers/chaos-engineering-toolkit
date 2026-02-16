const apiBase = '/api';
let blotter = [];
let lastLatMs = null;

const fmtNow = () => new Date().toLocaleTimeString();
const setHtml = (id, html) => document.getElementById(id).innerHTML = html;
const setText = (id, txt) => document.getElementById(id).textContent = txt;

async function call(path, opts={}) {
  const t0 = performance.now();
  const res = await fetch(`${apiBase}${path}`, { ...opts, headers: { 'Content-Type':'application/json', ...(opts.headers||{}) } });
  const txt = await res.text();
  lastLatMs = Math.round(performance.now() - t0);
  let body;
  try { body = JSON.parse(txt); } catch { body = txt; }
  return { status: res.status, body };
}

function renderBlotter() {
  document.getElementById('blotterBody').innerHTML =
    blotter.slice(0,10).map(r => `
      <tr>
        <td>${r.t}</td><td>${r.order_id||'-'}</td><td>${r.symbol}</td><td>${r.side}</td><td>${r.qty}</td><td>${r.status}</td>
      </tr>`).join('');
}

async function refreshHealth() {
  try {
    const r = await call('/healthz');
    const ok = r.status === 200;
    setHtml('healthMetric', ok ? '<span class="ok">GREEN</span>' : '<span class="warn">DEGRADED</span>');
    setText('healthSub', ok ? 'All systems nominal' : 'Investigate latency/errors');
    setText('latMetric', lastLatMs ? `${lastLatMs}ms` : '—');
    setHtml('dbMetric', r.body.db === 'up' ? '<span class="ok">UP</span>' : '<span class="down">DOWN</span>');
    setText('dbSub', r.body.db_detail ? r.body.db_detail : 'Connected');
    setHtml('apiStatus', ok ? '<span class="ok">OK</span>' : '<span class="warn">ISSUES</span>');
  } catch {
    setHtml('healthMetric', '<span class="down">RED</span>');
    setText('healthSub', 'Orders API unreachable');
    setHtml('apiStatus', '<span class="down">DOWN</span>');
  }
}

async function refreshPrices() {
  try {
    const r = await call('/prices');
    const rows = (r.body.prices || []).map(p => `
      <tr><td>${p.symbol}</td><td>${p.price}</td><td>${p.change}</td><td>${p.ts}</td></tr>
    `).join('');
    document.getElementById('pricesBody').innerHTML = rows || '<tr><td colspan="4">No prices</td></tr>';
  } catch {
    document.getElementById('pricesBody').innerHTML = '<tr><td colspan="4">Unable to load prices</td></tr>';
  }
}

async function submitOrder() {
  const symbol = document.getElementById('sym').value;
  const side = document.getElementById('side').value;
  const qty = Number(document.getElementById('qty').value || 1);
  const type = document.getElementById('type').value;
  const limitRaw = document.getElementById('limit').value;
  const payload = { item: symbol, qty, side, type, limit: limitRaw ? Number(limitRaw) : null };

  const r = await call('/orders', { method:'POST', body: JSON.stringify(payload) });
  const status = r.status === 200 ? 'ACCEPTED' : `ERROR (${r.status})`;
  blotter.unshift({ t: fmtNow(), order_id: r.body.order_id, symbol, side, qty, status });
  renderBlotter();
  document.getElementById('lastResp').textContent = JSON.stringify(r, null, 2);
  refreshHealth();
}

document.getElementById('submitBtn').onclick = submitOrder;
document.getElementById('refreshBtn').onclick = async () => { await refreshPrices(); await refreshHealth(); };

setInterval(refreshHealth, 2000);
setInterval(refreshPrices, 4000);
refreshPrices(); refreshHealth();
