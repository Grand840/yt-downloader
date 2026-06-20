import yt_dlp

def telecharger_playlist_mp3(url_playlist):
    # Configuration des options pour yt-dlp
    options = {
        'format': 'bestaudio/best', # Télécharge la meilleure qualité audio disponible
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',      # Conversion forcée en MP3
            'preferredquality': '192',    # Qualité audio (tu peux mettre '320' pour le max)
        }],
        # outtmpl définit comment nommer et ranger les fichiers
        # Ici : Dossier au nom de la playlist / Nom de la vidéo.mp3
        'outtmpl': '%(playlist_title)s/%(title)s.%(ext)s', 
        'ignoreerrors': True, # Passe à la vidéo suivante si l'une d'elles plante
        'extract_flat': False # Assure qu'on télécharge bien le contenu, pas juste les métadonnées
    }

    print("\n🚀 Lancement du téléchargement et de la conversion... Laisse la magie opérer !")

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url_playlist])
        print("\n✅ Terminé ! Toute la playlist est téléchargée et convertie en MP3 proprement.")
    except Exception as e:
        print(f"\n❌ Une erreur inattendue est survenue : {e}")

if __name__ == "__main__":
    print("--- 🎵 YouTube Playlist to MP3 Downloader 🎵 ---")
    lien = input("Colle le lien de la playlist YouTube ici : ")
    
    if lien.strip():
        telecharger_playlist_mp3(lien)
    else:
        print("Tu n'as pas entré de lien !")