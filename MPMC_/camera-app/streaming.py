import io
import logging
from threading import Condition
from pathlib import Path
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from picamera2.encoders import Quality, MJPEGEncoder
from picamera2.outputs import FileOutput
from camera import picam2

router = APIRouter()
CHUNK_SIZE = 1024 * 1024  # 1 MB per chunk
from recording_paths import recording_path


# --- MJPEG live stream ---
class StreamingOutput(io.BufferedIOBase):
    def __init__(self):
        self.frame = None
        self.condition = Condition()

    def write(self, buf):
        with self.condition:
            self.frame = buf
            self.condition.notify_all()

    def read(self):
        with self.condition:
            self.condition.wait()
            return self.frame


def generate_frames(output):
    while True:
        try:
            f = output.read()
            if f:
                yield (b"--frame\r\n"
                       b"Content-Type: image/jpeg\r\n\r\n" + f + b"\r\n")
        except Exception as e:
            logging.error(f"Error in generate_frames: {str(e)}")
            break

@router.get("/mjpeg")
async def mjpeg():
    """Live MJPEG video stream."""
    print("MJPEG started.")
    output = StreamingOutput()
    picam2.start_recording(MJPEGEncoder(), FileOutput(output), Quality.MEDIUM)
    return StreamingResponse(
        generate_frames(output),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )


# --- Chunked playback of saved recordings ---
def read_file_in_chunks(file_path: Path, start: int, end: int):
    """Yield file data in chunks between start and end bytes."""
    with open(file_path, "rb") as f:
        f.seek(start)
        remaining = end - start + 1
        while remaining > 0:
            chunk_size = min(CHUNK_SIZE, remaining)
            data = f.read(chunk_size)
            if not data:
                break
            yield data
            remaining -= len(data)


@router.get("/stream/{filename:path}")
async def stream_video(request: Request, filename: str):
    """Stream recorded video files with HTTP range support."""
    file_path = recording_path(filename)

    if not file_path.exists() or not file_path.is_file():
        raise HTTPException(status_code=404, detail="Video not found")
    print(file_path)
    file_size = file_path.stat().st_size
    range_header = request.headers.get("range")

    if range_header:
        # Example: "bytes=1048576-"
        bytes_range = range_header.strip().lower().replace("bytes=", "").split("-")
        try:
            start = int(bytes_range[0]) if bytes_range[0] else 0
            end = int(bytes_range[1]) if bytes_range[1] else file_size - 1
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid Range header")

        end = min(end, file_size - 1)
        if start < 0 or start > end:
            raise HTTPException(status_code=416, detail="Range not satisfiable")
        content_length = end - start + 1

        headers = {
            "Content-Range": f"bytes {start}-{end}/{file_size}",
            "Accept-Ranges": "bytes",
            "Content-Length": str(content_length),
            "Content-Type": "video/mp4",
        }

        return StreamingResponse(
            read_file_in_chunks(file_path, start, end),
            status_code=206,
            headers=headers,
        )

    # Full file if no range header
    headers = {
        "Content-Length": str(file_size),
        "Content-Type": "video/mp4",
        "Accept-Ranges": "bytes",
    }

    return StreamingResponse(
        read_file_in_chunks(file_path, 0, file_size - 1),
        headers=headers,
    )

