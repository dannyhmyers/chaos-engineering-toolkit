import json
import os
import random
import time
import requests
from dataclasses import dataclass
from flask import Flask, request, jsonify
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

PORT = int(os.getenv("PORT", "8080"))
FAULTS_FILE = os.getenv("FAULTS_FILE", "/tmp/faults.json")
INVENTORY_BASE = os.getenv("INVENTORY_BASE", "http://inventory-api:8081")  # routed via toxiproxy by default in compose
DB_HOST = os.getenv("DB_HOST", "postgres")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "orders")
DB_USER = os.getenv("DB_USER", "orders")
DB_PASSWORD = os.getenv("DB_PASSWORD", "orders")
DB_SSLMODE = os.getenv("DB_SSLMODE", "disable")

app = Flask(__name__)

REQS = Counter("http_requests_total", "HTTP requests", ["method", "route", "status"])
LAT = Histogram("http_request_duration_seconds", "Request latency", ["method", "route"],
                buckets=(0.01,0.025,0.05,0.1,0.2,0.3,0.5,1.0,2.0,5.0))
INFLIGHT = Gauge("http_inflight_requests", "In-flight requests")
DB_ERRORS = Counter("db_errors_total", "Database errors")
DB_LAT = Histogram("db_query_duration_seconds", "DB query latency (seconds)", buckets=(0.001,0.005,0.01,0.025,0.05,0.1,0.25,0.5,1,2))

@dataclass
class FaultConfig:
    mode: str = "off"  # off | slow_300ms | error_20pct | error_100pct | spike_latency
    target_route: str = "/orders"

def _read_faults() -> FaultConfig:
    try:
        with open(FAULTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return FaultConfig(**data)
    except Exception:
        return FaultConfig()

def _write_faults(cfg: FaultConfig) -> None:
    os.makedirs(os.path.dirname(FAULTS_FILE), exist_ok=True)
    with open(FAULTS_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg.__dict__, f)

def _maybe_inject_fault(route: str) -> None:
    cfg = _read_faults()
    if cfg.mode == "off" or (cfg.target_route and cfg.target_route != route):
        return
    if cfg.mode == "slow_300ms":
        time.sleep(0.3); return
    if cfg.mode == "spike_latency":
        if random.random() < 0.15: time.sleep(1.0)
        return
    if cfg.mode == "error_20pct":
        if random.random() < 0.2: raise RuntimeError("Injected 20% error fault")
        return
    if cfg.mode == "error_100pct":
        raise RuntimeError("Injected 100% error fault")

# --- Database helpers (Postgres) ---
import psycopg2

def _db_dsn() -> str:
    return f"dbname={DB_NAME} user={DB_USER} password={DB_PASSWORD} host={DB_HOST} port={DB_PORT} sslmode={DB_SSLMODE}"

def db_ping():
    start = time.time()
    try:
        conn = psycopg2.connect(_db_dsn(), connect_timeout=1)
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
            cur.fetchone()
        conn.close()
        DB_LAT.observe(time.time() - start)
        return True, "up"
    except Exception as e:
        DB_ERRORS.inc()
        return False, str(e)

def db_init():
    ok, _ = db_ping()
    if not ok:
        return
    try:
        conn = psycopg2.connect(_db_dsn(), connect_timeout=1)
        conn.autocommit = True
        with conn.cursor() as cur:
            cur.execute("""
              CREATE TABLE IF NOT EXISTS orders (
                id SERIAL PRIMARY KEY,
                order_id TEXT NOT NULL,
                item TEXT NOT NULL,
                qty INTEGER NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now()
              );
            """)
        conn.close()
    except Exception:
        DB_ERRORS.inc()
        return


@app.get("/")
def index():
    return jsonify(
        service="orders-api",
        downstream=INVENTORY_BASE,
        endpoints=["/healthz","/orders","/inventory","/admin/faults","/metrics"],
        hint="POST /orders; /inventory calls downstream via toxiproxy."
    )

@app.get("/healthz")
def healthz():
    ok, msg = db_ping()
    return jsonify(status="ok", db=("up" if ok else "down"), db_detail=("" if ok else msg))
@app.get("/readyz")
def readyz():
    ok, msg = db_ping()
    if ok:
        return jsonify(status="ready", db="up"), 200
    return jsonify(status="not_ready", db="down", db_detail=msg), 503


@app.post("/orders")
def create_order():
    route="/orders"; start=time.time(); INFLIGHT.inc(); status_code=200
    try:
        _maybe_inject_fault(route)
        body = request.get_json(silent=True) or {}
        item = body.get("item","widget")
        qty = int(body.get("qty",1))

        # Simulate downstream dependency lookup (inventory)
        _ = requests.get(f"{INVENTORY_BASE}/inventory", timeout=1.0)

        order_id = f"ord_{random.randint(100000,999999)}"
        try:
            t0 = time.time()
            conn = psycopg2.connect(_db_dsn(), connect_timeout=1)
            with conn.cursor() as cur:
                cur.execute("INSERT INTO orders(order_id,item,qty) VALUES (%s,%s,%s)", (order_id, item, qty))
                conn.commit()
            conn.close()
            DB_LAT.observe(time.time() - t0)
        except Exception as e:
            DB_ERRORS.inc()
            raise RuntimeError(f"DB write failed: {e}")
        return jsonify(order_id=order_id,item=item,qty=qty,status="created"), 200
    except Exception as e:
        status_code=500
        return jsonify(error=str(e)), 500
    finally:
        INFLIGHT.dec()
        LAT.labels("POST",route).observe(time.time()-start)
        REQS.labels("POST",route,str(status_code)).inc()


@app.get("/prices")
def prices():
    symbols = ["EURUSD", "GBPUSD", "USDJPY", "UST10Y", "SPX"]
    base = {"EURUSD": 1.08, "GBPUSD": 1.26, "USDJPY": 147.2, "UST10Y": 4.20, "SPX": 5150.0}
    out = []
    for s in symbols:
        b = base[s]
        px = b * (1 + (random.random() - 0.5) * 0.002)
        px = round(px, 4 if "USD" in s else 2)
        ch = round((random.random() - 0.5) * (0.02 if "USD" in s else 10), 4 if "USD" in s else 2)
        out.append({"symbol": s, "price": px, "change": ch, "ts": time.strftime("%H:%M:%S")})
    return jsonify(prices=out)

@app.get("/inventory")
def inventory():
    route="/inventory"; start=time.time(); INFLIGHT.inc(); status_code=200
    try:
        _maybe_inject_fault(route)
        r = requests.get(f"{INVENTORY_BASE}/inventory", timeout=1.0)
        return jsonify(r.json()), 200
    except Exception as e:
        status_code=500
        return jsonify(error=str(e)), 500
    finally:
        INFLIGHT.dec()
        LAT.labels("GET",route).observe(time.time()-start)
        REQS.labels("GET",route,str(status_code)).inc()

@app.post("/admin/faults")
def set_faults():
    data = request.get_json(force=True)
    cfg = FaultConfig(mode=data.get("mode","off"), target_route=data.get("target_route","/orders"))
    _write_faults(cfg)
    return jsonify(ok=True, config=cfg.__dict__)

@app.get("/admin/faults")
def get_faults():
    return jsonify(_read_faults().__dict__)

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    if not os.path.exists(FAULTS_FILE):
        _write_faults(FaultConfig())
    db_init()
    app.run(host="0.0.0.0", port=PORT)
