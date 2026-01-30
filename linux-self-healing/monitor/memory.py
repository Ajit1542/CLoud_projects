import psutil

def memory_usage():
    mem = psutil.virtual_memory()
    return mem.percent
