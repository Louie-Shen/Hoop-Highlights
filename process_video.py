import json
import subprocess
from pathlib import Path

with open("test-clip-list.json", "r", encoding="utf-8") as file:
    params = json.load(file)

#how to read our json? for loop?


def create_clip(input_video_path, start_time, duration, output_video_path):
    if not Path(input_video_path).is_file():
        raise FileNotFoundError(f"Input video file '{input_video_path}' does not exist.")
    if Path(output_video_path).exists():
        raise FileExistsError(f"Output video file '{output_video_path}' already exists.")
    if duration <= 0:
        raise ValueError("Duration must be a positive number.")

    if start_time < 0:
        raise ValueError("Start time must be a non-negative number.")


    command = [
        'ffmpeg',
        '-i', str(input_video_path),
        '-ss', str(start_time),
        '-t', str(duration),
        '-c', 'copy',
        str(output_video_path)
    ]

    subprocess.run(command, check=True)

def create_clips_from_json(json_path):
    with open(json_path, "r") as file:
        clip_requests = json.load(file)

    for clip_request in clip_requests:
        create_clip(
            clip_request["input_video"],
            clip_request["start_time"],
            clip_request["duration"],
            clip_request["output_video"]
        )