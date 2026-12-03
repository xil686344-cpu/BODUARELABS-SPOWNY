[🇬🇧 English](README.md) · 🇮🇹 **Italiano** · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# SPOWNY (spuni)

Scarica playlist e brani da link Spotify e YouTube.
Onesto per disegno: dai link Spotify prende i **metadati** (titolo,
artista, copertina), l'**audio** dalla corrispondenza su YouTube —
MP3 taggato con copertina, tutto sul tuo dispositivo.

![Demo di SPOWNY: incolla, scarica, salvato](docs/demo-spowny-it.gif)

![Schermata di salvataggio di SPOWNY](docs/screenshot-spowny-it.png)

## Come funziona

1. `spowny add <link Spotify/YouTube o titolo>` — i link vengono
   classificati, i brani Spotify diventano metadati, le playlist si
   espandono (servono credenziali Spotify gratis).
2. `spowny get` — scarica la coda: miglior audio, MP3 + copertina + tag.
3. `spowny list` — mostra la coda. Niente lascia mai la tua macchina
   tranne i download stessi. Oppure `spowny play "..."`: ascolti subito
   e il brano resta salvato in libreria — stessa fruizione di Spotify,
   file tuoi. Oppure registra col ● mentre suona (`spowny rec`): non
   un download, ciò che sente il microfono — salvato in libreria.

## Le versioni

- **PC** (`pc/`): motore Python reale + CLI, testato in CI (mai rete nei test).
- **Android** (`android/`): shell Kotlin (stesse regole link, coda locale).
- **iOS** (`ios/`): shell Swift/SwiftUI (stesse regole link, coda locale).
- Discorso serio: `docs/HOW_IT_WORKS.md`. Note mobile: `docs/MOBILE.md`.

## Avvio rapido PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    spowny add "https://open.spotify.com/track/..."
    spowny get
    # servono yt-dlp (incluso) + ffmpeg nel PATH per MP3/copertine

## Limiti onesti

L'audio Spotify è protetto: nessuno lo scarica direttamente e SPOWNY
non finge il contrario. Una corrispondenza YouTube sbagliata mostra
il suo titolo — la scarti, mai un file spacciato per un altro brano.

## Monterey su Mac Pro 2013 (Trashcan): TIPS e WORKAROUND

Pensato per questo Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6-core, 64 GB di RAM, doppia AMD FirePro D500 — con macOS Monterey (12.x)**, l'ultimo macOS ufficiale per questa macchina. Catalina resta supportata: sotto trovi note aggiuntive per Monterey.

- **PC su Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` con Python python.org Intel; i test girano senza rete.
- **Android**: compila con Android Studio (versione che supporta ancora Monterey — include già Java/JBR, niente JDK da installare).
- **WORKAROUND iOS**: per `ios/` serve Xcode (max 14.2 su Monterey): ok per sideload personale, le API nuovissime mancano — in alternativa usa la versione `pc/`.

## Licenza

MIT — vedi `LICENSE`.

<p align="center">BoduareLabs ©</p>
