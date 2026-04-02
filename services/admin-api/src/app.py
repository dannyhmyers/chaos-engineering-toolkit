from __future__ import annotations

import os
import subprocess
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

REPO = Path(os.getenv("REPO_PATH", "/repo")).resolve()
CHAOSCTL = str(REPO / "chaosctl")


def run(cmd: list[str], cwd: Path | None = None) -> tuple[int, str]:
    p = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    return p.returncode, p.stdout


@app.get("/healthz")
def healthz():
    return jsonify(status="ok", repo=str(REPO))


@app.get("/docker-debug")
def docker_debug():
    results = {}

    checks = {
        "docker_version": ["docker", "--version"],
        "docker_compose_version": ["docker", "compose", "version"],
        "docker_compose_ps": ["docker", "compose", "ps"],
    }

    for name, cmd in checks.items():
        rc, out = run(cmd, cwd=REPO)
        results[name] = {"rc": rc, "output": out}

    return jsonify(results)


@app.get("/experiments")
def experiments():
    rc, out = run([CHAOSCTL, "list"], cwd=REPO)
    exps = []
    for line in out.splitlines():
        line = line.strip()
        if line.startswith("- "):
            exps.append(line[2:].strip())
    return jsonify(experiments=exps, rc=rc, output=out)


@app.post("/experiments/run")
def experiments_run():
    body = request.get_json(force=True, silent=True) or {}
    exp = body.get("experiment")
    args = body.get("args") or {}

    if not exp:
        return jsonify(error="experiment is required"), 400

    cmd = [CHAOSCTL, "run", exp]
    for k, v in args.items():
        cmd += [f"--{k}", str(v)]

    rc, out = run(cmd, cwd=REPO)
    return jsonify(rc=rc, output=out)


@app.post("/experiments/stop")
def experiments_stop():
    rc, out = run([CHAOSCTL, "stop"], cwd=REPO)
    return jsonify(rc=rc, output=out)


@app.post("/stack/up")
def stack_up():
    rc, out = run(["docker", "compose", "up", "-d", "--build"], cwd=REPO)
    return jsonify(rc=rc, output=out)


@app.post("/stack/down")
def stack_down():
    rc, out = run(["docker", "compose", "down", "-v"], cwd=REPO)
    return jsonify(rc=rc, output=out)


@app.get("/stack/ps")
def stack_ps():
    rc, out = run(["docker", "compose", "ps"], cwd=REPO)
    return jsonify(rc=rc, output=out)


@app.post("/stack/clean-all")
def stack_clean_all():
    cmds = [
        [
            "docker", "rm", "-f",
            "orders-api", "inventory-api", "inventory-proxy",
            "postgres", "postgres-proxy", "toxiproxy-init",
            "prometheus", "grafana", "loadgen",
            "loki", "promtail", "tempo", "otel-collector",
            "chaos-trading-ui", "chaos-admin-ui", "admin-api"
        ],
        ["docker", "network", "prune", "-f"],
        ["docker", "volume", "prune", "-f"],
    ]

    steps = []
    rc_total = 0

    for cmd in cmds:
        rc, out = run(cmd, cwd=REPO)
        steps.append({"cmd": " ".join(cmd), "rc": rc, "output": out})
        if rc_total == 0 and rc != 0:
            rc_total = rc

    return jsonify(rc=rc_total, steps=steps)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8095)