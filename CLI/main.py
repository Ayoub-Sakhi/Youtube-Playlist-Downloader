import yt_dlp
import os
import sys

# Hook pour afficher la progression
def my_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '').strip()
        speed = d.get('_speed_str', '')
        eta = d.get('eta', '')
        sys.stdout.write(f"\rTéléchargement: {percent} | Vitesse: {speed} | Temps restant: {eta}s   ")
        sys.stdout.flush()
    elif d['status'] == 'finished':
        print("\n✅ Téléchargement terminé pour :", d['filename'])

def telecharger_playlist(url, dossier_sortie, mode):
    try:
        os.makedirs(dossier_sortie, exist_ok=True)

        # Options selon mode
        if mode == "1":  # Vidéo + audio
            format_choice = "bestvideo+bestaudio/best"
        else:  # Audio seul
            format_choice = "bestaudio/best"

        ydl_opts = {
            'outtmpl': f'{dossier_sortie}/%(title)s.%(ext)s',
            'format': format_choice,
            'progress_hooks': [my_hook],
            'noplaylist': False,  # Permet de gérer les playlists
            'ignoreerrors': True  # Ignore les vidéos qui posent problème
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

    except Exception as e:
        print("\n❌ Erreur lors du téléchargement :", str(e))

if __name__ == "__main__":
    url = input("🔗 Entrez l'URL de la playlist YouTube : ").strip()
    if not url:
        print("❌ URL invalide !")
        sys.exit(1)

    print("\n🎵 Choisissez le mode :")
    print("1. Vidéo + Audio")
    print("2. Audio seulement")
    mode = input("Votre choix (1/2) : ").strip()

    dossier_sortie = input("\n📂 Entrez le chemin du dossier de sortie (laisser vide = ./MesVideos) : ").strip()
    if not dossier_sortie:
        dossier_sortie = "MesVideos"

    print("\n🚀 Téléchargement en cours...\n")
    telecharger_playlist(url, dossier_sortie, mode)
