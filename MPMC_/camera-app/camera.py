from picamera2 import Picamera2
import os,threading
from datetime import datetime

picam2 = Picamera2()
picam2.configure(picam2.create_video_configuration(main={"size": (720, 720),"format": "RGB888"}))
picam2.start()

recording = False
video_filename = ""

def record_video():
    global recording, video_filename
    if recording:
        return
    
    base_dir = os.getenv("VIDEO_DIR", os.path.expanduser("~/videos"))
    current_date = datetime.now().strftime("%Y-%m-%d")
    date_dir = os.path.join(base_dir, current_date)
    os.makedirs(date_dir, exist_ok=True)
    video_filename = os.path.join(date_dir, f"video_{datetime.now().strftime('%H-%M-%S')}.mp4")

    picam2.start_and_record_video(video_filename, duration=10)
    recording = True
    print(f"Recording started: {video_filename}")

    threading.Timer(100, stop_video).start()
    return {"message": f"Recording started: {video_filename} for 10 seconds"}

def stop_video():
    global recording
    if not recording:
        return
    
    picam2.stop_recording()
    recording = False
    print("Recording stopped.")

