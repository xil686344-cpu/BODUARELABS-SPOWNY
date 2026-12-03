[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · 🇩🇪 **Deutsch**

# SPOWNY (spuni)

Lädt Playlists und Songs über Spotify- und YouTube-Links herunter.
Ehrlich gebaut: von Spotify kommen die **Metadaten** (Titel, Künstler,
Cover), das **Audio** vom passenden YouTube-Treffer — als getaggtes
MP3 mit Cover, alles auf deinem Gerät.

![SPOWNY-Demo: einfügen, laden, gespeichert](docs/demo-spowny-de.gif)

![SPOWNY-Speicherbildschirm](docs/screenshot-spowny-de.png)

## Funktionsweise

1. `spowny add <Spotify-/YouTube-Link oder Titel>` — Links werden
   klassifiziert, Spotify-Songs werden Metadaten, Playlists werden
   erweitert (gratis Spotify-Zugangsdaten nötig).
2. `spowny get` — lädt die Schlange: bestes Audio, MP3 + Cover + Tags.
3. `spowny list` — zeigt die Schlange. Nichts verlässt deinen Rechner
   außer den Downloads selbst. Oder `spowny play "..."`: sofort hören,
   der Song bleibt gespeichert — wie Spotify, deine Dateien.
   Oder nimm mit ● während der Wiedergabe auf (`spowny rec`): kein
   Download, nur was das Mikro hört — gespeichert in deiner Bibliothek.

## Die Versionen

- **PC** (`pc/`) : echte Python-Engine + CLI, in CI getestet (nie Netz in Tests).
- **Android** (`android/`) : Kotlin-Shell (gleiche Regeln, lokale Schlange).
- **iOS** (`ios/`) : Swift/SwiftUI-Shell (gleiche Regeln, lokale Schlange).
- Im Ernst: `docs/HOW_IT_WORKS.md`. Mobile Hinweise: `docs/MOBILE.md`.

## Schnellstart am PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    spowny add "https://open.spotify.com/track/..."
    spowny get
    # braucht yt-dlp (dabei) + ffmpeg im PATH für MP3/Cover

## Ehrliche Grenzen

Spotify-Audio ist geschützt: niemand lädt es direkt herunter und SPOWNY
behauptet nichts anderes. Ein falscher YouTube-Treffer zeigt seinen Titel —
du verwirfst ihn, nie eine Datei die sich als anderer Song ausgibt.

## Monterey auf Mac Pro 2013 (Trashcan): TIPPS und WORKAROUNDS

Gedacht für diesen Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-Kern-Xeon, 64 GB RAM, doppelte AMD FirePro D500 — mit macOS Monterey (12.x)**, dem letzten offiziellen macOS für dieses Gerät. Catalina wird weiterhin unterstützt: unten zusätzliche Hinweise für Monterey.

- **PC auf Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` mit Intel-Python von python.org; Tests laufen ohne Netz.
- **Android**: Mit Android Studio bauen (Version mit Monterey-Support — Java/JBR inklusive, kein JDK nötig).
- **WORKAROUND iOS**: `ios/` braucht Xcode (max. 14.2 auf Monterey): Für persönlichen Sideload OK, neueste APIs fehlen — sonst die `pc/`-Version nutzen.

## Lizenz

MIT — siehe `LICENSE`.

<p align="center">BoduareLabs ©</p>
