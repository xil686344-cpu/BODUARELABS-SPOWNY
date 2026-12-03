"""SPOWNY — consegne per la prossima IA."""

PC (`pc/spowny/`): urls (classify) + spotify (oEmbed/API) + youtube
(yt-dlp) + queue (JSON) + player (play/stream_and_save) + recorder (mic/loopback/auto) + cli
(add/list/get/play/library/rec). Test con fetcher/runner/backend finti, mai rete in CI.
Credenziali Spotify solo da env, mai nei file.

Mobile: shell fedeli (classify identica, coda locale, download su PC).
Android MainActivity.kt, iOS SpownyApp.swift. Docs: HOW_IT_WORKS
(onestà metadati/audio), MOBILE.

Da fare: copertina reale nei tag (già via --embed-thumbnail se ffmpeg
presente), ripresa download interrotti (--continue), UI PC (PySide?).
Mai promettere audio diretto da Spotify.
