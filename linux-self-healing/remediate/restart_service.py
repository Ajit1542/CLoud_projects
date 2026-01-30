import subprocess
from alerts.notifier import log, alert

def is_service_active(service):
    result = subprocess.run(
        ["systemctl", "is-active", service],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True
    )
    return result.stdout.strip() == "active"

def restart_service(service):
    subprocess.run(
        ["systemctl", "restart", service],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    alert(f"Service restarted: {service}")
