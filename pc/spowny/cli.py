"""CLI: spowny add/playlist/list/get/search. Tutto in locale, niente account."""

import argparse
import os
from pathlib import Path

from spowny import queue as Q
from spowny import spotify as SP
from spowny import urls, youtube as YT
from spowny import player as PL
from spowny import recorder as REC

HOME = Path.home() / ".spowny"
OUT = HOME / "music"


def _env() -> tuple[str, str]:
    return (os.environ.get("SPOTIFY_CLIENT_ID", ""),
            os.environ.get("SPOTIFY_CLIENT_SECRET", ""))


def cmd_add(args: argparse.Namespace) -> int:
    link = urls.classify(args.link)
    q = Q.Queue(HOME / "queue.json")
    cid, sec = _env()
    if link.kind == "spotify_track":
        tid = link.ref
        if cid and sec:
            meta = SP.track_full(tid, cid, sec)
        else:
            meta = SP.track_from_oembed(f"https://open.spotify.com/track/{tid}")
            print("Senza credenziali Spotify: titolo base da oEmbed. "
                  "Per copertina+album imposta SPOTIFY_CLIENT_ID/SECRET.")
        n = q.add(Q.Job(meta.search_query(), meta.title, via="spotify"))
        print(f"In coda ({n}): {meta.title} — {meta.display_artist}")
    elif link.kind == "spotify_playlist":
        if not (cid and sec):
            print("Le playlist Spotify richiedono SPOTIFY_CLIENT_ID/SECRET "
                  "(gratis dalla dashboard Spotify). Senza: incolla i brani uno a uno.")
            return 2
        tracks = SP.playlist_tracks(link.ref, cid, sec)
        for t in tracks:
            q.add(Q.Job(t.search_query(), t.title, via="spotify"))
        print(f"In coda {len(tracks)} brani dalla playlist.")
    elif link.kind == "youtube_video":
        url = f"https://www.youtube.com/watch?v={link.ref}"
        title = YT.video_title(url)
        n = q.add(Q.Job(url, title, via="youtube"))
        print(f"In coda ({n}): {title}")
    elif link.kind == "youtube_playlist":
        for u in YT.playlist_urls(link.ref):
            q.add(Q.Job(u, YT.video_title(u), via="youtube"))
        print("Playlist YouTube aggiunta alla coda.")
    else:
        n = q.add(Q.Job(link.ref, link.ref, via="search"))
        print(f"In coda ({n}): {link.ref}")
    return 0


def cmd_list(_: argparse.Namespace) -> int:
    q = Q.Queue(HOME / "queue.json")
    if not q.jobs:
        print("Coda vuota: spowny add <link|canzone>")
        return 0
    for i, j in enumerate(q.jobs, 1):
        mark = "✓" if j.done else "•"
        print(f"{i:3} {mark} [{j.via}] {j.title}")
    return 0


def cmd_get(args: argparse.Namespace) -> int:
    q = Q.Queue(HOME / "queue.json")
    todo = q.pending()
    if not todo:
        print("Niente da scaricare.")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    ok = 0
    for j in todo:
        print(f"[{ok + 1}/{len(todo)}] {j.title} …", flush=True)
        try:
            url = j.query if j.query.startswith("http") else YT.best_audio_url(j.query)
            artist = j.query.split(" - ")[0] if " - " in j.query else ""
            title = j.title
            r = YT.download(url, str(OUT), title, artist)
        except RuntimeError as e:
            print("  KO:", e)
            continue
        if r.ok:
            q.mark_done(j, r.path)
            ok += 1
            print("  OK:", r.path)
        else:
            print("  KO:", r.error)
    q.clear_done() if args.clean else None
    print(f"Fatti {ok}/{len(todo)}. Cartella: {OUT}")
    return 0


def cmd_library(_: argparse.Namespace) -> int:
    files = sorted(OUT.glob("*.mp3")) if OUT.is_dir() else []
    if not files:
        print(f"Libreria vuota ({OUT}). Ascolta qualcosa: spowny play <titolo>")
        return 0
    for i, f in enumerate(files, 1):
        print(f"{i:3} {f.stem}")
    return 0


def cmd_rec(args: argparse.Namespace) -> int:
    """Registra mentre suona: non un download, cio' che sente l'ingresso."""
    OUT.mkdir(parents=True, exist_ok=True)
    name = Q.safe_name(f"{args.artist} - {args.title}"
                       if args.artist else args.title)
    dest = OUT / f"{name}.wav"
    try:
        if args.auto:
            print("In ascolto… fai partire Spotify quando vuoi, "
                  "mi fermo da solo col silenzio.")
            take = REC.auto_record(REC.sd_chunk, silence_s=args.silence,
                                   max_s=args.seconds)
        else:
            print(f"Registrazione {args.seconds}s… fai partire il brano ORA.")
            take = REC.record(float(args.seconds))
    except RuntimeError as e:
        print("KO:", e)
        return 1
    REC.save_wav(take, dest)
    print("Salvato:", dest, "(converti in MP3 con: ffmpeg -i file.wav file.mp3)")
    return 0


def cmd_play(args: argparse.Namespace) -> int:
    """Player: streaming temporaneo, poi il file resta salvato in libreria."""
    target = args.what.strip()
    OUT.mkdir(parents=True, exist_ok=True)
    if target.isdigit():
        files = sorted(OUT.glob("*.mp3"))
        idx = int(target) - 1
        if idx < 0 or idx >= len(files):
            print("Numero fuori libreria: spowny library.")
            return 2
        print("Riproduco dalla libreria:", files[idx].stem)
        try:
            PL.play_file(str(files[idx]))
        except RuntimeError as e:
            print("KO:", e)
            return 1
        return 0
    try:
        url = target if target.startswith("http") else YT.best_audio_url(target)
    except RuntimeError as e:
        print("KO:", e)
        return 1
    name = Q.safe_name(target if not target.startswith("http") else YT.video_title(target))
    dest = OUT / f"{name}.mp3"
    print("Streaming + salvataggio:", name, "…", flush=True)
    try:
        final = PL.stream_and_save(url, dest)
    except RuntimeError as e:
        print("KO:", e)
        return 1
    print("Salvato:", final)
    try:
        PL.play_file(str(final))
    except RuntimeError as e:
        print("File salvo, ma KO player:", e)
        return 1
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(prog="spowny",
                                 description="Spowny: playlist e brani da Spotify/YouTube, in locale.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="aggiungi link Spotify/YouTube o titolo")
    a.add_argument("link")
    a.set_defaults(fn=cmd_add)
    li = sub.add_parser("list", help="mostra la coda")
    li.set_defaults(fn=cmd_list)
    g = sub.add_parser("get", help="scarica la coda in MP3")
    g.add_argument("--clean", action="store_true",
                   help="svuota i completati alla fine")
    g.set_defaults(fn=cmd_get)
    p = sub.add_parser("play", help="ascolta ora, resta salvato in libreria")
    p.add_argument("what", help="titolo, URL o numero da: spowny library")
    p.set_defaults(fn=cmd_play)
    lb = sub.add_parser("library", help="mostra gli MP3 salvati")
    lb.set_defaults(fn=cmd_library)
    r = sub.add_parser("rec", help="registra mentre suona (microfono/loopback)")
    r.add_argument("--seconds", type=float, default=180)
    r.add_argument("--title", required=True)
    r.add_argument("--artist", default="")
    r.add_argument("--auto", action="store_true",
                   help="parte da solo col primo suono, stop col silenzio")
    r.add_argument("--silence", type=float, default=5.0,
                   help="secondi di silenzio per fermarsi in --auto")
    r.set_defaults(fn=cmd_rec)
    args = ap.parse_args()
    raise SystemExit(args.fn(args))
