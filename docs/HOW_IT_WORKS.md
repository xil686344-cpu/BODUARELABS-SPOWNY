# SPOWNY — come funziona davvero (leggere prima di promettere)

## Spotify dà i metadati, non l'audio

L'API di Spotify non permette di scaricare l'audio dei brani (è protetto).
SPOWNY quindi fa come tutti i tool onesti del settore:

1. Dal link Spotify legge i **metadati**: titolo, artista, album, copertina.
2. Costruisce la ricerca `"Artista - Titolo"`.
3. Scarica la **migliore corrispondenza audio da YouTube** via `yt-dlp`,
   in MP3 con copertina e tag incorporati.

Se la corrispondenza è sbagliata, la vedi dal titolo e la scarti:
mai un file spacciato per un altro.

## Due livelli di metadati Spotify

- **Senza credenziali**: titolo + artista dalla pagina oEmbed pubblica.
  Basta per scaricare. Le playlist intere NON si leggono così:
  incolla i brani uno a uno.
- **Con credenziali gratis** (dashboard Spotify → app → `SPOTIFY_CLIENT_ID`
  + `SPOTIFY_CLIENT_SECRET`): titolo, artisti, album, copertina per ogni
  brano + lettura completa di playlist e album.

## YouTube diretto

Video e playlist YouTube si scaricano senza giri: video → MP3,
playlist → un MP3 per video. Link privati o rimossi falliscono
con messaggio onesto, mai file vuoti.

## Requisiti PC

`pip install yt-dlp` (incluso nelle dipendenze) + `ffmpeg` nel PATH
per MP3/copertine. Senza ffmpeg, `yt-dlp` segnala l'errore e SPOWNY
lo riporta tale e quale.

## Modalità player (stessa fruizione di Spotify)

`spowny play "<titolo>"` cerca, scarica in un file temporaneo (la "memoria"),
ti fa ascoltare subito e poi **gli dà il nome e lo salva** in
`~/.spowny/music`. `spowny play 3` rigioca dalla libreria, `spowny library`
la mostra. Più ascolti, più la libreria cresce — come le "playlist"
di Spotify, ma i file sono tuoi, in locale, senza account.

Serve un player audio: `mpv`, `ffplay` (ffmpeg) o `afplay` (macOS, incluso
in Xcode). Se manca, SPOWNY salva comunque il file e te lo dice.

## Modalità registratore (non un download)

`spowny rec --title "Midnight Sun" --artist "Neon Coast"`, o il pulsante
● sul telefono: registra **mentre il brano suona** da microfono (telefono)
o da ingresso/loopback (PC, es. BlackHole su macOS). Non scarica niente:
cattura ciò che sente, gli dà il nome e lo salva in libreria.

Perché è onesto: è quello che fa un microfono da sempre, nessuna protezione
rotta, nessuna promessa di qualità da studio. La qualità è quella della
sorgente: loopback sul PC > telefono vicino alla cassa > microfono
dall'altra parte della stanza. Consiglio pratico: fai suonare il brano
su un dispositivo e registra dall'altro.

## Registrazione automatica mentre Spotify suona

- **PC**: `spowny rec --auto --title "X" --artist "Y"` — resta in ascolto,
  parte da solo al primo suono sopra soglia e si ferma dopo 5 s di silenzio
  (`--silence N`, `--seconds` = durata massima). Fai partire Spotify quando
  vuoi: pensa a tutto lui.
- **Android**: `SpotifyWatchService` legge la notifica multimediale di
  Spotify (titolo/artista) e registra un file per brano, da solo. Richiede
  l'accesso alle notifiche (vedi `docs/MOBILE.md`) e il microfono.
- **iOS**: impossibile per sandbox di sistema — solo ● manuale.

## Mobile

Le app Android/iOS classificano i link e tengono la coda locale
con le stesse regole del PC. Il download vero resta sul PC:
i telefoni non eseguono `yt-dlp` in modo affidabile e dirlo
sarebbe disonesto. Dettagli: `docs/MOBILE.md`.
