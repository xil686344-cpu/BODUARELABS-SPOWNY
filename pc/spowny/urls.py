"""Riconosce che link hai incollato: Spotify, YouTube o semplice ricerca."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Link:
    kind: str  # spotify_track | spotify_playlist | youtube_video | youtube_playlist | search
    ref: str   # id Spotify, id/video YouTube, URL playlist o testo ricerca


def classify(raw: str) -> Link:
    s = raw.strip()
    if "open.spotify.com" in s:
        tail = s.split("open.spotify.com/")[-1].split("?")[0].strip("/")
        parts = tail.split("/")
        if len(parts) >= 2 and parts[0] in ("track", "playlist", "album"):
            kind = "spotify_track" if parts[0] == "track" else "spotify_playlist"
            if parts[0] == "album":
                kind = "spotify_playlist"  # gli album si trattano come playlist
            return Link(kind, parts[1])
        raise ValueError("Link Spotify non capito: servono track, playlist o album.")
    if "youtu.be/" in s:
        vid = s.split("youtu.be/")[-1].split("?")[0].split("&")[0].strip("/")
        if not vid:
            raise ValueError("Link YouTube corto senza id video.")
        return Link("youtube_video", vid)
    if "youtube.com" in s or "music.youtube.com" in s:
        if "list=" in s:
            lst = s.split("list=")[-1].split("&")[0]
            return Link("youtube_playlist", lst)
        if "watch" in s and "v=" in s:
            vid = s.split("v=")[-1].split("&")[0]
            return Link("youtube_video", vid)
        raise ValueError("Link YouTube non capito: incolla un video o una playlist.")
    if not s:
        raise ValueError("Stringa vuota: incolla un link o un titolo da cercare.")
    return Link("search", s)
