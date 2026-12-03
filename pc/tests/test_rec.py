import wave

from spowny import recorder as REC


def fake_backend(seconds):
    n = int(seconds * 8000)
    return REC.Take([0.5] * n, 8000)


def test_record_and_save_wav(tmp_path):
    take = REC.record(1.0, backend=fake_backend)
    assert take.sample_rate == 8000 and len(take.samples) == 8000
    dest = tmp_path / "Neon Coast - Midnight Sun.wav"
    out = REC.save_wav(take, dest)
    assert out == dest and dest.is_file()
    with wave.open(str(dest), "rb") as w:
        assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 8000)
        assert w.getnframes() == 8000


def test_record_without_backend_nor_package(monkeypatch):    import builtins
    real_import = builtins.__import__

    def boom(*a, **k):
        if a and a[0] == "sounddevice":
            raise ImportError("no sd")
        return real_import(*a, **k)

    monkeypatch.setattr(builtins, "__import__", boom)
    try:
        REC.record(1.0)
    except RuntimeError as e:
        assert "sounddevice" in str(e)
    else:
        raise AssertionError("doveva fallire senza sounddevice")


def test_auto_starts_on_sound_stops_on_silence():
    silence = REC.Take([0.0] * 4000, 8000)
    tone = REC.Take([0.4] * 4000, 8000)
    seq = [silence, silence, tone, tone, tone,
           silence, silence, silence, silence, silence, silence]
    it = iter(seq)
    take = REC.auto_record(lambda s: next(it), threshold=0.02,
                           max_s=60, silence_s=2.0, chunk_s=0.5)
    # 3 chunk di tono + 4 di silenzio (2.0s) = 7 chunk da 4000 campioni
    assert len(take.samples) == 7 * 4000


def test_auto_no_audio_raises():
    silence = REC.Take([0.0] * 4000, 8000)
    try:
        REC.auto_record(lambda s: silence, max_s=2, chunk_s=0.5)
    except RuntimeError as e:
        assert "Nessun audio" in str(e)
    else:
        raise AssertionError("doveva fallire senza audio")
