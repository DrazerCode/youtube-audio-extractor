import PyInstaller.__main__

PyInstaller.__main__.run([
    "main.py",
    "--name=YouTubeAudioExtractor",
    "--onefile",
    "--windowed",
    "--add-data=assets;assets",
    "--collect-all=yt_dlp",
    "--hidden-import=yt_dlp",
    "--clean",
])