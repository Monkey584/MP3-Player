""" import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

button_row = tk.Frame(window)
button_row.pack(pady=10)

tk.Button(button_row, text="OK").pack(side="left", padx=5)
tk.Button(button_row, text="Cancel").pack(side="left", padx=5)

window.mainloop() """


""" import tkinter as tk

window = tk.Tk()
window.title("Sign Up")

tk.Label(window, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
name_entry = tk.Entry(window)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(window, text="Email:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
email_entry = tk.Entry(window)
email_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Button(window, text="Submit").grid(row=2, column=0, columnspan=2, pady=10)

window.columnconfigure(1, weight=1)   # column 1 grows when the window grows
name_entry.grid(row=0, column=1, sticky="ew")   # and the entry stretches to fill it

window.mainloop() """


""" import tkinter as tk

window = tk.Tk()
window.title("Sign Up")
window.configure(bg="#e8eef7")
window.geometry("320x260")

# --- pack() is used for the window's own widgets ---
title = tk.Label(
    window, text="Join the Club",
    font=("Arial", 18, "bold"), fg="#1a365d", bg="#e8eef7",
)
title.pack(pady=(15, 5))

card = tk.Frame(window, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x")

# --- grid() is used inside the card (a different container) ---
tk.Label(card, text="Name:", bg="white").grid(row=0, column=0, sticky="e", padx=8, pady=8)
name_entry = tk.Entry(card, width=22)
name_entry.grid(row=0, column=1, padx=8, pady=8)

tk.Label(card, text="Email:", bg="white").grid(row=1, column=0, sticky="e", padx=8, pady=8)
email_entry = tk.Entry(card, width=22)
email_entry.grid(row=1, column=1, padx=8, pady=8)

submit = tk.Button(
    window, text="Submit",
    font=("Arial", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,
)
submit.pack(pady=10)

window.mainloop()"""


import os
import pygame
import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.geometry("500x400")
window.title("Mp3")

tk.Label(window, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
name_entry = tk.Entry(window)
name_entry.grid(row=0, column=1, padx=5, pady=5)


window.columnconfigure(1, weight=1)
window.rowconfigure(2, weight=1)
name_entry.grid(row=0, column=1, sticky="ew")

song_folder = os.path.dirname(__file__)
songs = sorted(
    os.path.join(song_folder, filename)
    for filename in os.listdir(song_folder)
    if filename.lower().endswith(".mp3")
)
current_song = None
playback_check = None


def play_song(index):
    global current_song, playback_check

    if not songs:
        messagebox.showerror("No songs found", f"No MP3 files found in: {song_folder}")
        return

    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        pygame.mixer.music.load(songs[index])
        pygame.mixer.music.play()
    except pygame.error as error:
        messagebox.showerror("Playback error", str(error))
        return

    print(f"Playing: {os.path.basename(songs[index])}")
    if playback_check is not None:
        window.after_cancel(playback_check)
    current_song = index
    playback_check = window.after(250, check_playback)


def check_playback():
    global playback_check
    playback_check = None

    if pygame.mixer.music.get_busy():
        playback_check = window.after(250, check_playback)
    elif current_song is not None and current_song + 1 < len(songs):
        play_song(current_song + 1)

def main(check):
    if current_song is None:
        play_song(0)
    else:
        play_song(current_song)
        check +=1
        print(check)
        return(check)
    if check % 2 == 0:
        pygame.mixer.pause()
        return(check)


def previous():
    if current_song is None:
        play_song(0)
    else:
        play_song((current_song - 1) % len(songs))


def next_song():
    if current_song is None:
        play_song(0)
    else:
        play_song((current_song + 1) % len(songs))


for column in range(3):
    window.columnconfigure(column, weight=1)

tk.Button(window, text="Start", command=main(0)).grid(row=2, column=1, sticky="sew", padx=50, pady=30)
tk.Button(window, text="Previous", command=previous).grid(row=2, column=0, sticky="sw", padx=50, pady=30)
tk.Button(window, text="Next", command=next_song).grid(row=2, column=2, sticky="se", padx=50, pady=30)

window.mainloop()