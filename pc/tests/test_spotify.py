import json

from spowny import spotify as SP


def fake_oembed(url: str, headers=None, timeout=20) -> bytes:
    assert "oembed" in url
    return json.dumps({"title": "Midnight Sun", "author_name": "Neon Coast",
                       "provider_name": "Spotify"}).decode().encode()


def test_oembed_title_artist():
    m = SP.track_from_oembed("https://open.spotify.com/track/x", fetcher=fake_oembed)
    assert m.title == "Midnight Sun"
    assert m.search_query() == "Neon Coast - Midnight Sun"


def test_playlist_fake_api():
    calls = []

    def fake(url: str, headers=None, timeout=20) -> bytes:
        calls.append(url)
        if "api/token" in url:
            raise AssertionError("token via _http_post, non fetcher")
        return json.dumps({
            "items": [
                {"track": {"name": "Uno", "artists": [{"name": "A"}],
                            "album": {"name": "Al", "images": [{"url": "http://c/1.jpg"}]}}},
                {"track": {"name": "Due", "artists": [{"name": "B"}],
                            "album": {"name": "Al", "images": []}}},
            ],
            "next": None}).decode().encode()

    # token finto: sostituzione temporanea del flusso privato
    real_post = SP._http_post
    SP._http_post = lambda *a, **k: json.dumps({"access_token": "T"}).decode().encode()
    try:
        tracks = SP.playlist_tracks("pl1", "id", "sec", fetcher=fake)
    finally:
        SP._http_post = real_post
    assert [t.title for t in tracks] == ["Uno", "Due"]
    assert tracks[0].cover_url == "http://c/1.jpg"
    assert tracks[1].cover_url == ""
