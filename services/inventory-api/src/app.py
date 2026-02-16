import os
import time
from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

PORT = int(os.getenv("PORT","8081"))
app = Flask(__name__)

REQS = Counter("http_requests_total", "HTTP requests", ["method","route","status"])
LAT = Histogram("http_request_duration_seconds", "Request latency", ["method","route"],
                buckets=(0.01,0.025,0.05,0.1,0.2,0.3,0.5,1.0,2.0,5.0))
INFLIGHT = Gauge("http_inflight_requests","In-flight requests")

@app.get("/healthz")
def healthz():
    return jsonify(status="ok")

@app.get("/inventory")
def inventory():
    route="/inventory"; start=time.time(); INFLIGHT.inc(); status_code=200
    try:
        return jsonify(widget=120,gizmo=75,sprocket=42), 200
    finally:
        INFLIGHT.dec()
        LAT.labels("GET",route).observe(time.time()-start)
        REQS.labels("GET",route,str(status_code)).inc()

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
