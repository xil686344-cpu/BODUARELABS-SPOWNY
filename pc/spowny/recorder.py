"""Registratore: cattura cio' che suona (microfono o loopback) e lo salva."""

import wave
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Take:
    samples: list[float]  # mono in [-1, 1]
    sample_rate: int


def record(seconds: float, backend=None) -> Take:
    """Registra N secondi. Backend iniettabile (test); default: sounddevice."""
    if backend is not None:
        return backend(seconds)
    try:
        import sounddevice as sd
    except ImportError:
        raise RuntimeError("Registrazione: serve il pacchetto 'sounddevice' "
                           "(pip install sounddevice) e un microfono/loopback.")
    data = sd.rec(int(seconds * 44100), samplerate=44100, channels=1,
                  dtype="float32", blocking=True)
    return Take([float(x[0]) for x in data], 44100)


def rms_of(samples: list[float]) -> float:
    if not samples:
        return 0.0
    return (sum(s * s for s in samples) / len(samples)) ** 0.5


def auto_record(chunk_fn, threshold: float = 0.02, max_s: float = 600.0,
                silence_s: float = 5.0, chunk_s: float = 0.5,
                sample_rate: int = 44100) -> Take:
    """Parte da sola quando sente audio, si ferma dopo `silence_s` di silenzio.

    `chunk_fn(secondi)` registra un pezzetto (iniettabile nei test).
    """
    captured: list[float] = []
    silent = 0.0
    started = False
    elapsed = 0.0
    while elapsed < max_s:
        take = chunk_fn(chunk_s)
        elapsed += chunk_s
        level = rms_of(take.samples)
        if not started:
            if level >= threshold:
                started = True
                captured.extend(take.samples)
                silent = 0.0
            continue
        captured.extend(take.samples)
        if level < threshold:
            silent += chunk_s
            if silent >= silence_s:
                break
        else:
            silent = 0.0
    if not started:
        raise RuntimeError("Nessun audio rilevato: alza il volume o "
                           "controlla microfono/loopback.")
    return Take(captured, sample_rate)


def sd_chunk(seconds: float) -> Take:
    try:
        import sounddevice as sd
    except ImportError:
        raise RuntimeError("Registrazione: serve 'sounddevice' (pip install sounddevice).")
    data = sd.rec(int(seconds * 44100), samplerate=44100, channels=1,
                  dtype="float32", blocking=True)
    return Take([float(x[0]) for x in data], 44100)


def save_wav(take: Take, path: Path) -> Path:
    """Salva WAV 16-bit. Ritorna il percorso."""
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = [max(-1.0, min(1.0, s)) for s in take.samples]
    frames = b"".join(int(s * 32767).to_bytes(2, "little", signed=True)
                      for s in pcm)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(take.sample_rate)
        w.writeframes(frames)
    return path
