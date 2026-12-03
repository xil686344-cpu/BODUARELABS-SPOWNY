from spowny import urls


def test_spotify_track():
    l = urls.classify("https://open.spotify.com/track/abc123?si=xyz")
    assert (l.kind, l.ref) == ("spotify_track", "abc123")


def test_spotify_playlist_and_album():
    assert urls.classify("https://open.spotify.com/playlist/pl1").kind == "spotify_playlist"
    assert urls.classify("https://open.spotify.com/album/al9").kind == "spotify_playlist"


def test_youtube_forms():
    assert urls.classify("https://youtu.be/dQw4w9WgXcQ") == urls.Link("youtube_video", "dQw4w9WgXcQ")
    assert urls.classify("https://www.youtube.com/watch?v=abc&list=PL1").kind == "youtube_video"
    assert urls.classify("https://www.youtube.com/playlist?list=PL1") == urls.Link("youtube_playlist", "PL1")
    assert urls.classify("https://music.youtube.com/watch?v=abc").kind == "youtube_video"


def test_search_passthrough():
    assert urls.classify("guanciale pancetta carbonara") == urls.Link("search", "guanciale pancetta carbonara")
