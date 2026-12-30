import psutil
from fastapi import APIRouter

router=APIRouter()

@router.get("/pi-stats")
def get_pi_stats():
    cpu = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    temp = None
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            temp = round(int(f.read()) / 1000, 1)
    except FileNotFoundError:
        temp = "N/A"

    return {
        "cpu": cpu,
        "memory": memory.percent,
        "disk": disk.percent,
        "temperature": temp
    }
