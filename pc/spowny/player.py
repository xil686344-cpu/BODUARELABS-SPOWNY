"""Modalita' player: ascolti in streaming, il brano resta salvato in libreria."""

import shutil
import subprocess
import tempfile
from pathlib import Path


def find_player() -> str | None:
    """Primo player disponibile: mpv, ffplay (ffmpeg) o afplay (macOS)."""
    for binary in ("mpv", "ffplay", "afplay"):
        if shutil.which(binary):
            return binary
    return None


def play_file(path: str, player: str | None = None,
              runner=subprocess.run) -> None:
    """Riproduce un file locale. Errore onesto se manca il player."""
    player = player or find_player()
    if player is None:
        raise RuntimeError("Nessun player (mpv/ffplay/afplay). "
                           "Su macOS basta Xcode (afplay incluso).")
    if player == "mpv":
        cmd = ["mpv", "--no-video", path]
    elif player == "ffplay":
        cmd = ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", path]
    else:
        cmd = ["afplay", path]
    r = runner(cmd, timeout=3600)
    if r.returncode not in (0, None):
        raise RuntimeError("Player uscito con errore.")


def stream_and_save(url: str, out_path: Path,
                    runner=subprocess.run) -> Path:
    """Scarica in un file temporaneo (la 'memoria'), da' il nome e salva.

    Ritorna il percorso finale. Il chiamante riproduce il temporaneo
    e poi sposta: se l'ascolto si interrompe, niente file a meta'.
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
        tmp_path = tmp.name
    p = runner(["yt-dlp", url, "--no-playlist",
                "-x", "--audio-format", "mp3", "--audio-quality", "0",
                "-o", tmp_path,
                "--quiet", "--no-warnings", "--no-progress"],
               capture_output=True, text=True, timeout=900)
    if p.returncode != 0:
        Path(tmp_path).unlink(missing_ok=True)
        err = ((p.stderr or "").strip().splitlines() or ["errore yt-dlp"])
        raise RuntimeError("Stream fallito: " + err[-1])
    final = out_path
    Path(tmp_path).replace(final)
    return final
