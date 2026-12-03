"""Audio da YouTube via yt-dlp: miglior audio + copertina + tag. Solo stdlib qui."""

import json
import shutil
import subprocess
from dataclasses import dataclass


@dataclass
class DlResult:
    ok: bool
    path: str = ""
    error: str = ""


def have_ytdlp() -> bool:
    return shutil.which("yt-dlp") is not None


def best_audio_url(query: str, runner=subprocess.run) -> str:
    """Prima corrispondenza YouTube per 'Artista - Titolo' (o URL diretto)."""
    if query.startswith("http"):
        return query
    probe = runner(["yt-dlp", f"ytsearch1:{query}", "--print", "%(webpage_url)s",
                    "--no-playlist", "--quiet", "--no-warnings"],
                   capture_output=True, text=True, timeout=60)
    url = (probe.stdout or "").strip().splitlines()
    if probe.returncode != 0 or not url:
        raise RuntimeError("Nessuna corrispondenza su YouTube per: " + query)
    return url[0]


def download(url: str, out_dir: str, title: str, artist: str = "",
             runner=subprocess.run) -> DlResult:
    """Scarica e tagga: MP3 + copertina + metadati. Ritorna il percorso o l'errore."""
    if not have_ytdlp():
        return DlResult(False, error="yt-dlp non trovato: pip install yt-dlp (e ffmpeg per gli MP3).")
    safe = "".join(c if (c.isalnum() or c in " -_") else "_" for c in
                   (f"{artist} - {title}" if artist else title)).strip()[:120]
    tag = title.replace(":", " ").replace("\n", " ")[:200]
    cmd = ["yt-dlp", url, "--no-playlist",
           "-x", "--audio-format", "mp3", "--audio-quality", "0",
           "--embed-metadata", "--embed-thumbnail",
           "--parse-metadata", f"%(title)s:{tag}",
           "-o", f"{out_dir}/{safe}.%(ext)s",
           "--quiet", "--no-warnings", "--no-progress"]
    try:
        p = runner(cmd, capture_output=True, text=True, timeout=900)
    except subprocess.TimeoutExpired:
        return DlResult(False, error="Download scaduto (timeout).")
    if p.returncode != 0:
        err = (p.stderr or "").strip().splitlines()
        return DlResult(False, error="yt-dlp: " + (err[-1] if err else "errore sconosciuto"))
    return DlResult(True, path=f"{out_dir}/{safe}.mp3")


def playlist_urls(list_id: str, runner=subprocess.run) -> list[str]:
    """Tutti i video di una playlist YouTube (solo URL, niente download)."""
    p = runner(["yt-dlp", f"https://www.youtube.com/playlist?list={list_id}",
                "--flat-playlist", "--print", "%(webpage_url)s",
                "--quiet", "--no-warnings"],
               capture_output=True, text=True, timeout=120)
    if p.returncode != 0:
        raise RuntimeError("Playlist YouTube illeggibile (privata? link errato?).")
    return [u for u in (p.stdout or "").strip().splitlines() if u.startswith("http")]


def video_title(url: str, runner=subprocess.run) -> str:
    p = runner(["yt-dlp", url, "--print", "%(title)s", "--no-playlist",
                "--quiet", "--no-warnings"],
               capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        return url
    return ((p.stdout or "").strip().splitlines() or [url])[0]
