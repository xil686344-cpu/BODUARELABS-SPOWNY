from pathlib import Path

from spowny import player as PL


class FakeCompleted:
    def __init__(self, rc=0, stdout="", stderr=""):
        self.returncode = rc
        self.stdout = stdout
        self.stderr = stderr


def test_find_player_none(monkeypatch):
    monkeypatch.setattr(PL.shutil, "which", lambda _: None)
    assert PL.find_player() is None


def test_play_file_missing_player(monkeypatch):
    monkeypatch.setattr(PL, "find_player", lambda: None)
    try:
        PL.play_file("x.mp3")
    except RuntimeError as e:
        assert "Nessun player" in str(e)
    else:
        raise AssertionError("doveva fallire senza player")


def test_play_file_uses_ffplay(monkeypatch):
    seen = []
    monkeypatch.setattr(PL, "find_player", lambda: "ffplay")
    PL.play_file("x.mp3", runner=lambda *a, **k: (seen.extend(a[0]), FakeCompleted())[1])
    assert seen[0] == "ffplay" and "-autoexit" in seen


def test_stream_and_save_renames(tmp_path):
    def fake(cmd, **k):
        # simula yt-dlp: scrive il temporaneo richiesto con -o
        out = cmd[cmd.index("-o") + 1]
        Path(out).write_bytes(b"MP3")
        return FakeCompleted()
    dest = tmp_path / "Neon Coast - Midnight Sun.mp3"
    final = PL.stream_and_save("http://yt/v", dest, runner=fake)
    assert final == dest and dest.read_bytes() == b"MP3"


def test_stream_and_save_failure_cleans(tmp_path):
    def fake(cmd, **k):
        return FakeCompleted(rc=1, stderr="boom")
    try:
        PL.stream_and_save("http://yt/v", tmp_path / "x.mp3", runner=fake)
    except RuntimeError as e:
        assert "Stream fallito" in str(e)
    else:
        raise AssertionError("doveva fallire")
    assert list(tmp_path.glob("*.mp3")) == []
