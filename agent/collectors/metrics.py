from datetime import datetime, timezone
import subprocess

def sh(cmd):
    return subprocess.check_output(cmd, shell=True).decode().strip()

def get_metrics(vm_id):
    cpu_idle = float(sh("top -b -n1 | awk '/Cpu\\(s\\)/{print $8}'"))
    cpu_usage = 100.0 - cpu_idle

    used, total = map(float, sh("free -m | awk '/Mem:/ {print $3 \"/\" $2}'").split("/"))
    mem_used_pct = (used / total) * 100.0

    root_used_pct = float(sh("df -P / | awk 'NR==2{print $5}'").strip('%'))

    return {
        "vmId": vm_id,
        "ts": datetime.now(timezone.utc).isoformat(),
        "cpu_usage_pct": round(cpu_usage, 2),
        "mem_used_pct": round(mem_used_pct, 2),
        "root_used_pct": round(root_used_pct, 2),
        "net_in_kbps": None,
        "net_out_kbps": None
    }

