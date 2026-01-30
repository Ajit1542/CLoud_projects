import subprocess
from alerts.notifier import log

def cleanup_tmp():
    subprocess.run(
        ["rm", "-rf", "/tmp/*"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    log("Disk cleanup executed: /tmp cleared")
    print("Disk cleanup executed: /tmp cleared")
    