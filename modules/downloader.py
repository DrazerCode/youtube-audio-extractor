from pathlib import Path
import yt_dlp
from modules.utils import resource_path


class YouTubeDownloader:
    """Descarga la mejor pista de audio y la convierte a MP3."""

    def __init__(self, output_dir, log_callback=None):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.log = log_callback or print

    def _ffmpeg_location(self):
        bundled = resource_path("assets/ffmpeg.exe")
        if bundled.exists():
            return str(bundled.parent)
        return None

    def get_info(self, url: str):
        with yt_dlp.YoutubeDL({"quiet": True, "skip_download": True}) as ydl:
            return ydl.extract_info(url, download=False)

    def download_audio(self, url: str, progress_hook=None):
        opts = {
            "format": "bestaudio/best",
            "outtmpl": str(self.output_dir / "%(title)s.%(ext)s"),
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
            "progress_hooks": [progress_hook] if progress_hook else [],
            "quiet": True,
            "no_warnings": False,
            "noplaylist": True,
        }
        ff = self._ffmpeg_location()
        if ff:
            opts["ffmpeg_location"] = ff

        self.log(f"→ Descargando: {url}")
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=True)
        self.log(f"✓ Listo: {info.get('title')}.mp3")
        return info