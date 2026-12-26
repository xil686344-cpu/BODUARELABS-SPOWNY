🇬🇧 **English** · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# SPOWNY (spooni)

Playlist and song downloader for Spotify and YouTube links.
Honest by design: Spotify links give **metadata** (title, artist, cover),
the **audio** comes from the matching YouTube result — saved as tagged
MP3 with cover, all on your device.

![SPOWNY demo: paste, download, saved](docs/demo-spowny-en.gif)

![SPOWNY saved screen](docs/screenshot-spowny-en.png)

## How it works

1. `spowny add <Spotify/YouTube link or title>` — links are classified,
   Spotify tracks resolve to metadata, playlists expand (needs free
   Spotify credentials).
2. `spowny get` — downloads the queue: best audio, MP3 + cover + tags.
3. `spowny list` — shows the queue. Nothing ever leaves your machine
   except the downloads themselves. Or `spowny play "..."`: listen now,
   the track stays saved in your library — same feel as Spotify, your files.
   Or hit ● while it plays (`spowny rec`): not a download, just what
   the mic hears — saved to your library.

## The builds

- **PC** (`pc/`): real Python engine + CLI, tested in CI (no network in tests).
- **Android** (`android/`): Kotlin shell (same link rules, local queue).
- **iOS** (`ios/`): Swift/SwiftUI shell (same link rules, local queue).
- Real talk: `docs/HOW_IT_WORKS.md`. Mobile notes: `docs/MOBILE.md`.

## PC quickstart

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    spowny add "https://open.spotify.com/track/..."
    spowny get
    # needs yt-dlp (included) + ffmpeg in PATH for MP3/covers

## Honest limits

Spotify audio is DRM-protected: nobody can download it directly, SPOWNY
doesn't pretend otherwise. A wrong YouTube match shows its title —
you discard it, never a file pretending to be another song.

## Monterey on Mac Pro 2013 (Trashcan): TIPS and WORKAROUNDS

Written for this Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-core Xeon, 64 GB RAM, dual AMD FirePro D500 — running macOS Monterey (12.x)**, the last official macOS for this machine. Catalina is still supported: below are extra notes for Monterey.

- **PC on Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` with python.org Intel Python; tests run with no network.
- **Android**: build with Android Studio (a version that still supports Monterey — it bundles Java/JBR, no JDK to install).
- **WORKAROUND iOS**: `ios/` needs Xcode (max 14.2 on Monterey): fine for personal sideload, newest APIs missing — otherwise use the `pc/` version.

## License

MIT — see `LICENSE`.

<p align="center">BoduareLabs ©</p>

## Linea base di pensiero — metodo "Ruoli, non contenitori" (2026-12-26)
Vedi `METODO-LINEA-BASE.md` nella root di questa repo (testo completo, 8 fasi).
Attivala con: "applica la linea base" / "brainstorming vero" / "non e' il massimo".
Regola: classifica prima i vincoli (H hard / E engineering / C convenzionale / I ignoto), separa i ruoli dai contenitori, prototipo minimo con soglia scritta prima. Ogni "impossibile" va datato: "impossibile con [strumenti] al [data]".
