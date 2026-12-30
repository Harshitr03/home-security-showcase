import subprocess

print("Starting Python script...")
fastapi_process = subprocess.Popen(["python3", "-m","uvicorn", "main:app", "--host", "127.0.0.1", "--port", "5000","--reload"], cwd="MPMC_/camera-app/")

print("Starting Next.js application...")
nextjs_process = subprocess.Popen(["npm", "run", "dev"], cwd="MPMC_/home-sec/")

fastapi_process.wait()
nextjs_process.wait()