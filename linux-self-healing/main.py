import yaml
from monitor.cpu import cpu_usage
from monitor.memory import memory_usage
from monitor.disk import disk_usage
from remediate.cleanup_disk import cleanup_tmp
from alerts.notifier import alert, log
from remediate.restart_service import is_service_active, restart_service

with open("config/thresholds.yaml") as f:
    config = yaml.safe_load(f)

cpu = cpu_usage()
mem = memory_usage()
disk = disk_usage(config["disk_path"])

log(f"CPU={cpu}% MEM={mem}% DISK={disk}%")

if cpu > config["cpu"]["critical"]:
    alert(f"CPU CRITICAL: {cpu}%")

if mem > config["memory"]["critical"]:
    alert(f"MEMORY CRITICAL: {mem}%")

if disk > config["disk"]["critical"]:
    cleanup_tmp()
    alert(f"DISK CRITICAL: {disk}% — cleanup triggered")

for service in config["services"]:
    if not is_service_active(service):
        restart_service(service)
    