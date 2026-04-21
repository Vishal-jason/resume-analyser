import psutil
import time

def get_stats():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    return cpu, memory, disk

def display(cpu, memory, disk):
    print("-" * 40)
    print("CPU Usage    :", cpu, "%")
    print(f"Memory Usage : {memory.used / (1024**3):.2f} / {memory.total / (1024**3):.2f} GB")
    print(f"Disk Usage   : {disk.used / (1024**3):.2f} / {disk.total / (1024**3):.2f} GB")

while True:
    cpu, memory, disk = get_stats()
    display(cpu, memory, disk)
    time.sleep(2)
