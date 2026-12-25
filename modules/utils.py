import sys
from pathlib import Path


def resource_path(relative: str) -> Path:
    """Devuelve ruta válida tanto en desarrollo como dentro del .exe."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).parent.parent))
    return base / relative


def get_default_output_dir() -> Path:
    return Path.home() / "Downloads" / "YouTubeAudio"