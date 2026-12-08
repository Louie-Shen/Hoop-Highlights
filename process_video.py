import subprocess
from pathlib import Path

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
