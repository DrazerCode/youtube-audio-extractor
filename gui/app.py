import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from modules.downloader import YouTubeDownloader
from modules.utils import get_default_output_dir


class App:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("YouTube → MP3")
        self.root.geometry("640x420")
        self._build_ui()

    def _build_ui(self):
        pad = {"padx": 10, "pady": 5}

        tk.Label(self.root, text="URL de YouTube:").pack(anchor="w", **pad)
        self.url_var = tk.StringVar()
        tk.Entry(self.root, textvariable=self.url_var).pack(fill="x", **pad)

        tk.Label(self.root, text="Carpeta de salida:").pack(anchor="w", **pad)
        row = tk.Frame(self.root)
        row.pack(fill="x", **pad)
        self.dir_var = tk.StringVar(value=str(get_default_output_dir()))
        tk.Entry(row, textvariable=self.dir_var).pack(side="left", fill="x", expand=True)
        tk.Button(row, text="...", command=self._pick_dir).pack(side="left")

        self.progress = ttk.Progressbar(self.root, mode="determinate")
        self.progress.pack(fill="x", **pad)

        self.status_var = tk.StringVar(value="Listo")
        tk.Label(self.root, textvariable=self.status_var, anchor="w").pack(fill="x", **pad)

        self.btn = tk.Button(self.root, text="⬇ Descargar MP3", command=self._start)
        self.btn.pack(**pad)

        self.log_box = tk.Text(self.root, height=10, state="disabled")
        self.log_box.pack(fill="both", expand=True, **pad)

    def _pick_dir(self):
        d = filedialog.askdirectory(initialdir=self.dir_var.get())
        if d:
            self.dir_var.set(d)

    def _log(self, msg: str):
        self.root.after(0, self._append_log, msg)

    def _append_log(self, msg: str):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", msg + "\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def _set_progress(self, pct: float, status: str | None = None):
        self.progress["value"] = pct
        if status:
            self.status_var.set(status)

    def _progress_hook(self, d):
        if d["status"] == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate")
            if total:
                pct = d["downloaded_bytes"] / total * 100
                self.root.after(0, self._set_progress, pct, f"Descargando… {pct:.1f}%")
        elif d["status"] == "finished":
            self.root.after(0, self._set_progress, 100, "Convirtiendo a MP3…")
            self._log("Descarga completada, convirtiendo…")

    def _start(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Introduce una URL.")
            return
        self.btn.config(state="disabled")
        self.progress["value"] = 0
        threading.Thread(target=self._worker, args=(url,), daemon=True).start()

    def _worker(self, url: str):
        try:
            dl = YouTubeDownloader(self.dir_var.get(), log_callback=self._log)
            dl.download_audio(url, progress_hook=self._progress_hook)
            self.root.after(0, self._set_progress, 100, "✓ Completado")
        except Exception as e:
            self._log(f"✗ Error: {e}")
            self.root.after(0, self._set_progress, 0, "Error")
        finally:
            self.root.after(0, lambda: self.btn.config(state="normal"))


def run_app():
    root = tk.Tk()
    App(root)
    root.mainloop()