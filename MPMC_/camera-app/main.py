from fastapi import FastAPI, BackgroundTasks
from camera import record_video,stop_video,recording
from streaming import router as streaming_router
from file_manager import router as file_router
from stats import router as stats_router
app = FastAPI()
app.include_router(streaming_router)
app.include_router(file_router)
app.include_router(stats_router)

@app.post("/start_recording")
def start_recording(background_tasks: BackgroundTasks):
    background_tasks.add_task(record_video)
    return {"message": "Recording started manually"}

@app.post("/stop_recording")
def stop_recording():
    stop_video()
    return {"message": "Recording stopped manually"}

@app.get("/recording_status")
def get_recording_status():
    """Return the current recording status."""
    global recording
    return {"recording": recording}

