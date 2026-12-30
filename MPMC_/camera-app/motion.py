from gpiozero import MotionSensor
import threading
from notification import notify

def motion_detector():
    pir = MotionSensor(15)
    while True:
        pir.wait_for_motion()
        print("Motion detected!")
        # threading.Thread(target=record_video).start()  # Start recording in background
        threading.Thread(target=notify).start()  # Send configured SMTP alert
        # notify()
        pir.wait_for_no_motion()
        print("No motion detected. Stopping recording.")

threading.Thread(target=motion_detector, daemon=True).start()
