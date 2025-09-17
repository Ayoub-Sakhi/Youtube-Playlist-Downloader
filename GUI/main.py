import threading
import yt_dlp
import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

def my_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '').strip()
        speed = d.get('_speed_str', '')
        eta = d.get('eta', '')
        log_text.insert(tk.END, f"\rTéléchargement: {percent} | Vitesse: {speed} | Temps restant: {eta}s\n")
        log_text.see(tk.END)
        root.update_idletasks()
    elif d['status'] == 'finished':
        log_text.insert(tk.END, f"\n✅ Téléchargement terminé pour : {d['filename']}\n")
        log_text.see(tk.END)

def telecharger_playlist(url, dossier_sortie, mode):
    format_choice = "bestvideo+bestaudio/best" if mode == "video" else "bestaudio/best"
    os.makedirs(dossier_sortie, exist_ok=True)
    ydl_opts = {
        'outtmpl': f'{dossier_sortie}/%(title)s.%(ext)s',
        'format': format_choice,
        'progress_hooks': [my_hook],
        'noplaylist': False,
        'ignoreerrors': True
    }
    try:
        log_text.insert(tk.END, f"\n🚀 Début du téléchargement...\n")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        messagebox.showinfo("Succès", "Téléchargement terminé !")
    except Exception as e:
        messagebox.showerror("Erreur", str(e))

def start_download_thread():
    url = url_entry.get().strip()
    dossier_sortie = folder_var.get() or "MesVideos"
    mode = mode_var.get()
    thread = threading.Thread(target=telecharger_playlist, args=(url, dossier_sortie, mode))
    thread.start()

# Choisir un dossier
def choisir_dossier():
    dossier = filedialog.askdirectory()
    if dossier:
        folder_var.set(dossier)

# --- Interface Tkinter ---
root = tk.Tk()
root.title("YouTube Playlist Downloader")
root.geometry("600x400")

tk.Label(root, text="Entrez l'URL de la playlist YouTube :").pack(pady=5)
url_entry = tk.Entry(root, width=70)
url_entry.pack(pady=5)

folder_var = tk.StringVar()
tk.Button(root, text="Choisir le dossier de sortie", command=choisir_dossier).pack(pady=5)
tk.Label(root, textvariable=folder_var).pack()

mode_var = tk.StringVar(value="video")
tk.Radiobutton(root, text="Vidéo + Audio", variable=mode_var, value="video").pack()
tk.Radiobutton(root, text="Audio seulement", variable=mode_var, value="audio").pack()

tk.Button(root, text="Télécharger", command=start_download_thread, bg="green", fg="white").pack(pady=10)

log_text = scrolledtext.ScrolledText(root, height=10, width=70)
log_text.pack(pady=10)

root.mainloop()
