import platform, subprocess

def sh(cmd, shell=False):
    return subprocess.check_output(cmd, shell=shell).decode().strip()

def get_inventory(tags, provider, vm_id=None):
    hostname = platform.node()
    vmId = vm_id or hostname
    cores = int(sh(["nproc"]))
    mem_mb = int(sh("free -m | awk '/Mem:/ {print $2}'", shell=True))
    os_name = sh("awk -F= '/^NAME=/{print $2}' /etc/os-release | tr -d '\"'", shell=True)
    os_ver  = sh("awk -F= '/^VERSION_ID=/{print $2}' /etc/os-release | tr -d '\"'", shell=True)
    ips = sh("hostname -I || echo ''", shell=True).split()
    return {
        "vmId": vmId,
        "hostname": hostname,
        "provider": provider,
        "os": {"name": os_name, "version": os_ver},
        "cpu_cores": cores,
        "memory_mb": mem_mb,
        "disks": [{"mount": "/", "total_gb": 0}],
        "ips": ips,
        "tags": tags
    }

