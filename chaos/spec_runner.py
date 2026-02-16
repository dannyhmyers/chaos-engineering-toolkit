import sys
import subprocess
from pathlib import Path

try:
    import yaml
except Exception as e:
    print("Missing dependency: pyyaml. Install with: pip install pyyaml")
    raise

def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd))
    subprocess.check_call(cmd)

def main():
    if len(sys.argv) != 2:
        print("Usage: spec_runner.py <spec.yaml>")
        sys.exit(1)

    spec_path = Path(sys.argv[1])
    data = yaml.safe_load(spec_path.read_text(encoding="utf-8"))

    steps = data.get("steps", [])
    if not steps:
        print("No steps found in spec.")
        sys.exit(1)

    for s in steps:
        exp = s["experiment"]
        args = s.get("args", {})
        cmd = ["./chaosctl", "run", exp]
        for k, v in args.items():
            cmd += [f"--{k}", str(v)]
        run(cmd)

if __name__ == "__main__":
    main()
