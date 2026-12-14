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

window = tk.Tk()
window.geometry("500x400")
window.title("Mp3")

tk.Label(window, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
name_entry = tk.Entry(window)
name_entry.grid(row=0, column=1, padx=5, pady=5)


for column in range(3):
    window.columnconfigure(column, weight=1)
window.rowconfigure(2, weight=1)
name_entry.grid(row=0, column=1, sticky="ew")

tk.Checkbutton()

songs = []
current_song_index = -1
playback_poll_id = None


def schedule_playback_poll():
    global playback_poll_id
    if playback_poll_id is None:
        playback_poll_id = window.after(100, poll_playback)


def play_song(index):
    global current_song_index
    current_song_index = index
    song_path = songs[index]
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
    print(f"Playing: {os.path.basename(song_path)}")
    schedule_playback_poll()


def poll_playback():
    global playback_poll_id
    playback_poll_id = None
    if pygame.mixer.music.get_busy():
        schedule_playback_poll()
    elif current_song_index + 1 < len(songs):
        play_song(current_song_index + 1)


def main():
    global songs
    if not pygame.mixer.get_init():
        pygame.mixer.init()

    song_folder = os.path.dirname(__file__)
    songs = sorted(
        os.path.join(song_folder, filename)
        for filename in os.listdir(song_folder)
        if filename.lower().endswith(".mp3")
    )

    if not songs:
        raise FileNotFoundError(f"No MP3 files found in: {song_folder}")

    play_song(0)


def previous_song():
    if current_song_index >= 0:
        play_song(max(0, current_song_index - 1))


def next_song():
    if current_song_index + 1 < len(songs):
        play_song(current_song_index + 1)


tk.Button(window, text="Previous", command=previous_song).grid(
    row=2, column=0, sticky="sw", padx=20, pady=30
)
tk.Button(window, text="Start", command=main).grid(
    row=2, column=1, sticky="s", padx=20, pady=30
)
tk.Button(window, text="Next", command=next_song).grid(
    row=2, column=2, sticky="se", padx=20, pady=30
)

window.mainloop()