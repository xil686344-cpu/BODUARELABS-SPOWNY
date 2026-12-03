# SPOWNY — note mobile (shell fedeli)

La classificazione dei link (`classify`) è identica al PC (`pc/spowny/urls.py`):
stessi input, stesse etichette (`spotify`, `playlist`, `youtube`, `search`).
La coda è locale al telefono; il download MP3 vero (yt-dlp + ffmpeg)
avviene sul PC con la stessa coda (`spowny get`).

## Android (Android Studio)

1. Apri `android/`, lascia scaricare Gradle.
2. Collega un telefono, premi Run, concedi il microfono (serve per ●).
3. Incolla un link, verifica l'etichetta, confronta col PC.
4. Registratore: premi ●, fai suonare il brano, premi ■. Il file `.m4a`
   resta nei file dell'app. Se l'altra app vieta la cattura diretta,
   registra dall'altoparlante col microfono.
5. Automatico (Spotify): Impostazioni → App → Accesso speciale → Accesso
   alle notifiche → attiva Spowny. Da quel momento, quando Spotify suona,
   parte da sola e salva un file per brano (`spotify-Artista - Titolo.m4a`).
   Si ferma al cambio brano o alla chiusura di Spotify. Riapri Spowny per
   vedere i file in coda.

## iOS (Xcode 15+, iOS 17+)

1. Crea un progetto e trascina `Spowny/*.swift`.
2. Aggiungi `NSMicrophoneUsageDescription` all'Info del target.
3. Esegui su iPhone vero, confronta le etichette col PC.
4. Registratore: solo microfono (iOS non permette altro) — fai suonare
   il brano su un altro dispositivo e registra da vicino.
5. Automatico come su Android NON si può: iOS non fa vedere alle app
   cosa suonano le altre. Resta il pulsante ● manuale.
