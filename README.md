# YouTube Playlist to MP3 Downloader 🎵

Ce projet est un script Python simple qui permet de télécharger l'intégralité d'une playlist YouTube et de convertir toutes ses vidéos en fichiers audio MP3 de haute qualité. Il utilise la bibliothèque performante `yt-dlp` et `ffmpeg`.

## Prérequis

- Python 3 installé sur votre machine.
- `ffmpeg` doit être installé sur votre système (nécessaire pour la conversion en MP3).
  - Sous Ubuntu/Debian : `sudo apt install ffmpeg`
  - Sous macOS : `brew install ffmpeg`
  - Sous Windows : Téléchargez-le via [le site officiel](https://ffmpeg.org/download.html) ou via scoop/choco.

## Installation et Exécution

Voici les étapes pour préparer l'environnement et exécuter le script :

1. **Créer un environnement virtuel :**
   ```bash
   python3 -m venv venv
   ```

2. **Activer l'environnement virtuel :**
   - Sur Linux / macOS :
     ```bash
     source venv/bin/activate
     ```
   - Sur Windows :
     ```cmd
     venv\Scripts\activate
     ```

3. **Installer les dépendances :**
   ```bash
   pip install -r requirements.txt
   ```

4. **Exécuter le script :**
   ```bash
   python yt_downloader.py
   ```

5. **Utilisation :**
   Lorsque le script vous le demande, collez simplement le lien de la playlist YouTube que vous souhaitez télécharger. Le script créera automatiquement un dossier au nom de la playlist et y placera tous les fichiers MP3 !

## Fichiers du Projet

- `yt_downloader.py` : Le script principal.
- `requirements.txt` : La liste des dépendances Python.
- `.gitignore` : Les règles d'ignorance pour Git (pour ne pas commit les musiques et l'environnement virtuel).
- `README.md` : Ce fichier de documentation.
