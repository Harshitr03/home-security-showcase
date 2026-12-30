# Smart Home Security System

**An edge-based home surveillance prototype combining Raspberry Pi hardware, computer vision and a full-stack web application.**

Built by Harshit Rawat as a personal engineering project. This is a public, sanitised copy of the source for portfolio review; the original repository and its history remain private.

## What it does

- **Live surveillance:** streams JPEG camera frames from a Raspberry Pi to a Next.js dashboard.
- **Recording and playback:** starts and stops recording, organises recordings by date and supports chunked HTTP video playback.
- **Motion alerts:** a separate PIR sensor module triggers an asynchronous email notification when run.
- **Device monitoring:** exposes CPU, memory, disk and temperature statistics.
- **Computer vision research:** separate training and inference notebooks prototype a multiclass CNN for suspicious activity recognition and OpenCV-based face recognition.

## System architecture

```mermaid
flowchart LR
    CAM["Pi camera"] --> API["FastAPI camera service"]
    PIR["PIR motion sensor"] --> ALERT["SMTP notification"]
    API --> BUFFER["MJPEG frame buffer"]
    API --> STORE["Local recordings"]
    BUFFER --> UI["Next.js dashboard"]
    STORE --> UI
    STATS["Pi system metrics"] --> UI
    CAM -. "frames / prototype" .-> CV["Computer vision notebooks"]
    CV --> CNN["CNN activity classification"]
    CV --> FACE["Haar cascades + LBPH recognition"]
```

The solid paths describe the web/hardware modules, including the separate motion-alert module. The dotted path describes the separately developed computer vision experiments; the notebooks are not wired into the public FastAPI service.

## AI / ML approach

| Component | Implementation |
| --- | --- |
| Activity classification | Keras CNN: grayscale 48 × 48 input, four convolutional blocks, dropout, dense layers and nine-class softmax output |
| Dataset preparation | Label filtering, majority-class downsampling, image normalisation and label encoding |
| Evaluation | Held-out split, classification report and confusion matrix |
| Face recognition | OpenCV frontal/profile Haar cascades and an LBPH recogniser trained on supplied reference images |
| Inference prototype | Frame preprocessing, model prediction and annotated MJPEG output |

The CNN is a frame-level classifier, not a validated production intrusion detection system. A robust deployment would need video-level dataset splits, false-positive analysis and temporal/real-world validation.

## Why this project was technically challenging

1. I combined embedded hardware, Python services and a Next.js dashboard while coordinating real-time camera access, recording and motion events.
2. I trained a CNN to classify suspicious activity and prototyped face recognition, balancing image preprocessing, class imbalance and inference complexity.
3. I built live streaming and chunked video playback, asynchronous alerts and device monitoring as parts of an end-to-end surveillance system.

## Repository layout

| Path | Contents |
| --- | --- |
| `MPMC_/camera-app/` | FastAPI backend, hardware and recording logic, streaming, notifications, file management and device metrics |
| `MPMC_/home-sec/` | Next.js web application |
| `Models/` | CNN training and computer vision inference notebooks, with notebook outputs cleared |
| `start.py` | Local development startup script |

## Running and reviewing the code

The backend requires compatible Raspberry Pi hardware, Raspberry Pi OS and the Picamera2, gpiozero, FastAPI, Uvicorn and psutil libraries. The frontend dependencies are listed in its package manifest.

For local development, set `VIDEO_DIR` to a directory for recordings (defaults to `~/videos`), and optionally configure `smtp_user` and `smtp_pass` as environment variables for the separate motion-alert module. To run that module, start it as part of a long-running Pi service. Install the frontend dependencies with `npm ci` inside `MPMC_/home-sec`, then run `python3 start.py` from the repository root. The API defaults to loopback port 5000; the Next.js development server proxies its `/py/` requests.

For the notebooks, provide your own appropriately licensed dataset, consenting reference images and trained model. No trained weights or private datasets are distributed here.

## Public showcase scope

Private configuration, access credentials, device-specific paths and URLs, personal images and recordings, notebook outputs, model binaries and packaged executables are excluded. Local defaults and recording-path validation are included to make this copy safer to review. This remains a research/development prototype, not a production-ready security product. Do not expose it directly to the internet; add authentication, authorisation, dependency updates and deployment hardening first.
