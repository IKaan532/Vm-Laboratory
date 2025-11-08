#!/usr/bin/env python3
import os, sys, time, socket, json
from datetime import datetime
from pathlib import Path
import requests, yaml
from collectors import system

def auto_vm_id():
    v = os.getenv("VM_ID")
    if v: return v.strip()
    try:
        mid = Path("/etc/machine-id").read_text().strip()
        if mid: return mid[:16]
    except Exception:
        pass
    return socket.gethostname()

CONFIG_PATH = os.getenv("VM_AGENT_CONFIG", "/opt/vm-agent/config.yaml")

def load_config():
    cfg = {}
    if Path(CONFIG_PATH).exists():
        cfg = yaml.safe_load(Path(CONFIG_PATH).read_text()) or {}
    cfg["vmId"] = (cfg.get("vmId") or "").strip() or auto_vm_id()
    cfg["api_url"] = os.getenv("API_URL", cfg.get("api_url"))
    cfg["token"] = os.getenv("API_TOKEN", cfg.get("token"))
    cfg["interval_sec"] = int(cfg.get("interval_sec", 30))
    if not cfg.get("api_url") or not cfg.get("token"):
        print("[ERROR] api_url/token yok (env ya da config verilmeli)."); sys.exit(1)
    return cfg

def post_json(url, token, data, max_retries=3):
    h = {"X-API-TOKEN": token, "Content-Type": "application/json"}
    for i in range(1, max_retries+1):
        try:
            r = requests.post(url, headers=h, json=data, timeout=5)
            if r.status_code in (200,201): return True
            print(f"[WARN] {url} -> {r.status_code} {r.text[:180]}")
        except Exception as e:
            print(f"[WARN] attempt {i} err: {e}")
        time.sleep(2*i)
    return False

def main():
    cfg = load_config()
    base, token, vmid, interval = cfg["api_url"], cfg["token"], cfg["vmId"], cfg["interval_sec"]
    print(f"[INFO] vm:{vmid} api:{base} interval:{interval}s")

    inv = system.collect_inventory()
    inv["vmId"] = vmid
    if post_json(f"{base}/inventory", token, inv):
        print("[OK] inventory")
    else:
        print("[ERR] inventory")

    url = f"{base}/metrics"
    while True:
        try:
            m = system.collect_metrics()
            m["vmId"] = vmid
            m["ts"] = datetime.utcnow().isoformat()
            if post_json(url, token, m):
                print(f"[OK] metrics {datetime.now().strftime('%H:%M:%S')}")
            else:
                print(f"[ERR] metrics {datetime.now().strftime('%H:%M:%S')}")
        except Exception as e:
            print(f"[EXC] {e}")
        time.sleep(interval)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("[INFO] stop")
    except Exception as e:
        print(f"[FATAL] {e}"); sys.exit(1)
