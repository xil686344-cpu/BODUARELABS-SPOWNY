"""Metadati Spotify: titolo, artisti, album, copertina. Niente audio da qui."""

import base64
import json
import urllib.parse
import urllib.request
from dataclasses import dataclass, field


@dataclass
class TrackMeta:
    title: str
    artists: list[str] = field(default_factory=list)
    album: str = ""
    cover_url: str = ""
    source: str = ""  # url Spotify originale, se noto

    @property
    def display_artist(self) -> str:
        return ", ".join(self.artists) if self.artists else "Sconosciuto"

    def search_query(self) -> str:
        return f"{self.display_artist} - {self.title}".strip(" -")


def _http_get(url: str, headers: dict | None = None, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "spowny/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _http_post(url: str, data: bytes, headers: dict, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def track_from_oembed(url: str, fetcher=_http_get) -> TrackMeta:
    """Senza credenziali: solo titolo + autore dalla pagina oEmbed pubblica."""
    api = "https://open.spotify.com/oembed?url=" + urllib.parse.quote(url, safe="")
    raw = json.loads(fetcher(api).decode("utf-8"))
    title = raw.get("title", "").strip()
    author = raw.get("provider_name", "")
    # oEmbed di Spotify: title = "Brano", author_name = "Artista".
    artist = raw.get("author_name", author).strip()
    return TrackMeta(title=title or url,
                     artists=[artist] if artist and artist != "Spotify" else [],
                     source=url)


def _api_token(client_id: str, client_secret: str) -> str:
    basic = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
    raw = _http_post("https://accounts.spotify.com/api/token",
                     data=b"grant_type=client_credentials",
                     headers={"Authorization": f"Basic {basic}",
                              "Content-Type": "application/x-www-form-urlencoded"})
    return json.loads(raw.decode("utf-8"))["access_token"]


def track_full(track_id: str, client_id: str, client_secret: str,
               fetcher=_http_get) -> TrackMeta:
    """Con credenziali (gratis, dashboard Spotify): metadati completi + copertina."""
    token = _api_token(client_id, client_secret)
    raw = json.loads(fetcher(
        f"https://api.spotify.com/v1/tracks/{track_id}",
        headers={"Authorization": f"Bearer {token}"}).decode("utf-8"))
    artists = [a["name"] for a in raw.get("artists", [])]
    images = raw.get("album", {}).get("images", [])
    cover = images[0]["url"] if images else ""
    return TrackMeta(title=raw.get("name", track_id), artists=artists,
                     album=raw.get("album", {}).get("name", ""),
                     cover_url=cover,
                     source=f"https://open.spotify.com/track/{track_id}")


def playlist_tracks(playlist_id: str, client_id: str, client_secret: str,
                    fetcher=_http_get) -> list[TrackMeta]:
    """Tutti i brani di playlist/album. Richiede credenziali, come sopra."""
    token = _api_token(client_id, client_secret)
    out: list[TrackMeta] = []
    url: str | None = (f"https://api.spotify.com/v1/playlists/{playlist_id}"
                       f"/tracks?limit=100&fields=items(track(name,artists(name),"
                       f"album(name,images(url)))),,next")
    if playlist_id.startswith("album:"):
        url = (f"https://api.spotify.com/v1/albums/{playlist_id[6:]}"
               f"/tracks?limit=50")
    while url:
        raw = json.loads(fetcher(url, headers={"Authorization": f"Bearer {token}"}
                                 ).decode("utf-8"))
        for item in raw.get("items", []):
            t = item.get("track", item)
            if not t or not t.get("name"):
                continue
            artists = [a["name"] for a in t.get("artists", [])]
            images = t.get("album", {}).get("images", [])
            out.append(TrackMeta(title=t["name"], artists=artists,
                                 album=t.get("album", {}).get("name", ""),
                                 cover_url=images[0]["url"] if images else ""))
        url = raw.get("next")
    return out
