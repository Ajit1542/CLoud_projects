import psutil

def disk_usage(path="/"):
    return psutil.disk_usage(path).percent
