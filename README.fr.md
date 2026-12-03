[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

# SPOWNY (spouni)

Télécharge playlists et morceaux depuis des liens Spotify et YouTube.
Honnête par conception : de Spotify il prend les **métadonnées** (titre,
artiste, pochette), l'**audio** depuis le résultat YouTube correspondant —
MP3 tagué avec pochette, tout sur ton appareil.

![Démo de SPOWNY : colle, télécharge, enregistré](docs/demo-spowny-fr.gif)

![Écran d'enregistrement de SPOWNY](docs/screenshot-spowny-fr.png)

## Fonctionnement

1. `spowny add <lien Spotify/YouTube ou titre>` — les liens sont classés,
   les morceaux Spotify deviennent des métadonnées, les playlists
   s'étendent (identifiants Spotify gratuits requis).
2. `spowny get` — télécharge la file : meilleur audio, MP3 + pochette + tags.
3. `spowny list` — affiche la file. Rien ne quitte ta machine sauf
   les téléchargements eux-mêmes. Ou `spowny play "..."` : tu écoutes
   aussitôt et le morceau reste enregistré — comme Spotify, tes fichiers.
   Ou enregistre avec ● pendant la lecture (`spowny rec`) : pas un
   téléchargement, ce que le micro entend — enregistré dans ta bibliothèque.

## Les versions

- **PC** (`pc/`) : vrai moteur Python + CLI, testé en CI (jamais de réseau en tests).
- **Android** (`android/`) : shell Kotlin (mêmes règles, file locale).
- **iOS** (`ios/`) : shell Swift/SwiftUI (mêmes règles, file locale).
- Sérieusement : `docs/HOW_IT_WORKS.md`. Notes mobiles : `docs/MOBILE.md`.

## Démarrage rapide sur PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    spowny add "https://open.spotify.com/track/..."
    spowny get
    # nécessite yt-dlp (inclus) + ffmpeg dans le PATH pour MP3/pochettes

## Limites honnêtes

L'audio Spotify est protégé : personne ne le télécharge directement et
SPOWNY ne prétend pas le contraire. Un mauvais résultat YouTube affiche
son titre — tu l'écartes, jamais un fichier déguisé en un autre morceau.

## Monterey sur Mac Pro 2013 (Trashcan) : TIPS et SOLUTIONS

Pensé pour ce Mac : **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6 cœurs, 64 Go de RAM, double AMD FirePro D500 — sous macOS Monterey (12.x)**, le dernier macOS officiel pour cette machine. Catalina reste pris en charge : ci-dessous des notes pour Monterey.

- **PC sur Monterey** : `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` avec Python Intel de python.org ; les tests tournent sans réseau.
- **Android** : compile avec Android Studio (version supportant encore Monterey — Java/JBR inclus, rien à installer).
- **WORKAROUND iOS** : `ios/` exige Xcode (max 14.2 sur Monterey) : OK pour sideload perso, les toutes dernières API manquent — sinon utilise la version `pc/`.

## Licence

MIT — voir `LICENSE`.

<p align="center">BoduareLabs ©</p>
