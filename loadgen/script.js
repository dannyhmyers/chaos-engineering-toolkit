import http from 'k6/http';
import { sleep, check } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'http://localhost:8080';
const RPS = parseFloat(__ENV.RPS || '6');

export const options = {
  scenarios: {
    steady: {
      executor: 'constant-arrival-rate',
      rate: RPS,
      timeUnit: '1s',
      duration: '24h',
      preAllocatedVUs: 20,
      maxVUs: 250,
    },
  },
};

export default function () {
  // 60% orders, 40% inventory
  if (Math.random() < 0.6) {
    const payload = JSON.stringify({ item: 'widget', qty: 1 + Math.floor(Math.random() * 3) });
    const res = http.post(`${BASE_URL}/orders`, payload, { headers: { 'Content-Type': 'application/json' } });
    check(res, { 'order ok or injected failure': (r) => r.status === 200 || r.status === 500 });
  } else {
    const res = http.get(`${BASE_URL}/inventory`);
    check(res, { 'inventory ok or injected failure': (r) => r.status === 200 || r.status === 500 });
  }
  sleep(0.1);
}
