"""Nomi file sicuri su Windows/macOS/Linux + coda dei download (JSON locale)."""

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path


def safe_name(s: str, max_len: int = 120) -> str:
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", s).strip().rstrip(".")
    return (s[:max_len] or "spowny").strip()


@dataclass
class Job:
    query: str       # cosa cercare/scaricare ("Artista - Titolo" o URL YT)
    title: str       # titolo mostrato
    via: str = ""    # "spotify" | "youtube" | "search"
    done: bool = False
    path: str = ""


class Queue:
    def __init__(self, file: Path):
        self.file = Path(file)
        self.jobs: list[Job] = []
        self.load()

    def load(self) -> None:
        if self.file.is_file():
            try:
                self.jobs = [Job(**j) for j in json.loads(self.file.read_text("utf-8"))]
            except (ValueError, TypeError):
                self.jobs = []

    def save(self) -> None:
        self.file.parent.mkdir(parents=True, exist_ok=True)
        self.file.write_text(json.dumps([asdict(j) for j in self.jobs],
                                       ensure_ascii=False, indent=1), "utf-8")

    def add(self, job: Job) -> int:
        if any(j.query == job.query and not j.done for j in self.jobs):
            return sum(1 for j in self.jobs if not j.done)
        self.jobs.append(job)
        self.save()
        return sum(1 for j in self.jobs if not j.done)

    def pending(self) -> list[Job]:
        return [j for j in self.jobs if not j.done]

    def mark_done(self, job: Job, path: str) -> None:
        job.done = True
        job.path = path
        self.save()

    def clear_done(self) -> int:
        before = len(self.jobs)
        self.jobs = [j for j in self.jobs if not j.done]
        self.save()
        return before - len(self.jobs)
