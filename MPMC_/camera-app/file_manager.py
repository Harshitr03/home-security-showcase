from pathlib import Path
from fastapi import APIRouter, HTTPException
from recording_paths import VIDEO_DIR, recording_path

router = APIRouter()


def list_files(directory):
    """Get files and folders inside the configured recording directory."""
    if not directory.is_dir():
        raise HTTPException(status_code=404, detail="Directory not found")
    items = []
    for item in directory.iterdir():
        if item.is_symlink():
            continue
        items.append({
            "name": item.name,
            "is_dir": item.is_dir(),
            "path": str(item.relative_to(VIDEO_DIR)),
        })
    return items


@router.get("/files")
def get_files(path: str = ""):
    return list_files(recording_path(path))


@router.delete("/delete_file/{file_path:path}")
def delete_file(file_path: str):
    file = recording_path(file_path)
    if not file.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    file.unlink()
    return {"message": "File deleted"}


@router.delete("/delete_folder/{file_path:path}")
def delete_folder(file_path: str):
    directory = recording_path(file_path)
    if directory == VIDEO_DIR or not directory.is_dir():
        raise HTTPException(status_code=404, detail="Directory not found")
    try:
        directory.rmdir()
    except OSError:
        raise HTTPException(status_code=409, detail="Directory is not empty or cannot be removed")
    return {"message": "Directory deleted"}
