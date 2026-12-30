"""Local recording directory and path containment for the public prototype."""
import os
from pathlib import Path
from fastapi import HTTPException

VIDEO_DIR = Path(os.getenv("VIDEO_DIR", "~/videos")).expanduser().resolve()


def recording_path(relative_path: str) -> Path:
    # The browser historically prepends a slash to nested recording paths.
    candidate = (VIDEO_DIR / relative_path.lstrip("/")).resolve()
    if not candidate.is_relative_to(VIDEO_DIR):
        raise HTTPException(status_code=400, detail="Invalid recording path")
    return candidate
