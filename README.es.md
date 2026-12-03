[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · 🇪🇸 **Español** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# SPOWNY (spuni)

Descarga playlists y canciones desde enlaces de Spotify y YouTube.
Honesto por diseño: de Spotify toma los **metadatos** (título, artista,
portada), el **audio** de la coincidencia en YouTube — MP3 etiquetado
con portada, todo en tu dispositivo.

![Demostración de SPOWNY: pega, descarga, guardado](docs/demo-spowny-es.gif)

![Pantalla de guardado de SPOWNY](docs/screenshot-spowny-es.png)

## Cómo funciona

1. `spowny add <enlace Spotify/YouTube o título>` — los enlaces se
   clasifican, las canciones de Spotify se vuelven metadatos, las
   playlists se expanden (requiere credenciales gratis de Spotify).
2. `spowny get` — descarga la cola: mejor audio, MP3 + portada + etiquetas.
3. `spowny list` — muestra la cola. Nada sale de tu máquina salvo
   las propias descargas. O `spowny play "..."`: escuchas al momento
   y queda guardado en tu biblioteca — como Spotify, archivos tuyos.
   O graba con ● mientras suena (`spowny rec`): no es descarga, lo que
   oye el micrófono — guardado en tu biblioteca.

## Las versiones

- **PC** (`pc/`): motor Python real + CLI, probado en CI (sin red en tests).
- **Android** (`android/`): shell Kotlin (mismas reglas, cola local).
- **iOS** (`ios/`): shell Swift/SwiftUI (mismas reglas, cola local).
- En serio: `docs/HOW_IT_WORKS.md`. Notas móviles: `docs/MOBILE.md`.

## Inicio rápido en PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    spowny add "https://open.spotify.com/track/..."
    spowny get
    # requiere yt-dlp (incluido) + ffmpeg en PATH para MP3/portadas

## Límites honestos

El audio de Spotify está protegido: nadie lo descarga directo y SPOWNY
no finge lo contrario. Una coincidencia errónea muestra su título —
la descartas, nunca un archivo haciéndose pasar por otra canción.

## Monterey en Mac Pro 2013 (Trashcan): TIPS y SOLUCIONES

Pensado para este Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon de 6 núcleos, 64 GB de RAM, doble AMD FirePro D500 — con macOS Monterey (12.x)**, el último macOS oficial para esta máquina. Catalina sigue siendo compatible: abajo hay notas adicionales para Monterey.

- **PC en Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` con Python Intel de python.org; los tests corren sin red.
- **Android**: compila con Android Studio (versión que aún soporte Monterey — ya trae Java/JBR, nada que instalar).
- **WORKAROUND iOS**: `ios/` necesita Xcode (máx. 14.2 en Monterey): vale para sideload personal, faltan las API más nuevas — si no, usa la versión `pc/`.

## Licencia

MIT — ver `LICENSE`.

<p align="center">BoduareLabs ©</p>
