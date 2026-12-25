import subprocess
from pathlib import Path
from modules.utils import resource_path


def to_mp3(input_file, bitrate: str = "192k") -> Path:
    input_file = Path(input_file)
    out = input_file.with_suffix(".mp3")
    ffmpeg = resource_path("assets/ffmpeg.exe")
    exe = str(ffmpeg) if ffmpeg.exists() else "ffmpeg"
    subprocess.run(
        [exe, "-y", "-i", str(input_file), "-vn", "-ab", bitrate, str(out)],
        check=True, capture_output=True,
    )
    return out