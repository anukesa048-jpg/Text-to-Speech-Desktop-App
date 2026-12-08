import customtkinter as ctk
import pygame
pygame.init()
pygame.mixer.init()
import os
from gtts import gTTS
from tkinter import filedialog
# Window appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Voice Studio - Text to Speech")
app.geometry("750x800")
app.resizable(True, True)

main_frame = ctk.CTkScrollableFrame(app, width=680, height=750)
main_frame.pack(fill="both", expand=True, padx=10, pady=10)

# Heading
title = ctk.CTkLabel(
    main_frame,
    text="VOICE STUDIO",
    font=("Arial", 30, "bold")
)
title.pack(pady=(30, 5))
subtitle = ctk.CTkLabel(
    main_frame,
    text="Turn your words into speech",
    font=("Arial", 15)
)
subtitle.pack(pady=5)

# Main text area
text_box = ctk.CTkTextbox(
    main_frame,
    width=620,
    height=150,
    corner_radius=15,
    font=("Arial", 16)
)
text_box.pack(pady=25, padx=30)
text_box.insert("1.0", "Type your text here...")

# Language selection
language_label = ctk.CTkLabel(
    main_frame,
    text="Choose Language",
    font=("Arial", 14, "bold")
)
language_label.pack(pady=5)
speed_label = ctk.CTkLabel(
    main_frame,
    text="Choose Speed",
    font=("Arial", 14, "bold")
)
speed_label.pack(pady=5)
volume_label = ctk.CTkLabel(
    main_frame,
    text="Volume: 100%",
    font=("Arial", 14, "bold")
)
def change_volume(value):
    volume = int(float(value))
    volume_label.configure(text=f"Volume: {volume}%")
    pygame.mixer.music.set_volume(volume / 100)
volume_label.pack(pady=5)
volume_slider = ctk.CTkSlider(
    main_frame,
    from_=0,
    to=100,
    width=300,
    command=change_volume
)
volume_slider.set(100)
volume_slider.pack(pady=10)
speed_menu = ctk.CTkOptionMenu(
    main_frame,
    values=["Normal", "Slow"]
)
speed_menu.pack(pady=5)
language_menu = ctk.CTkOptionMenu(
    main_frame,
    values=["English", "Hindi", "Telugu"]
)
language_menu.pack(pady=5)
def change_volume(value):
    volume = int(value)
    volume_label.configure(text=f"Volume: {volume}%")
    pygame.mixer.music.set_volume(volume / 100)
def speak_text():
    text = text_box.get("1.0", "end").strip()

    if not text:
        status.configure(text="Please enter some text!")
        return

    try:
        status.configure(text="Creating audio...")
        app.update()

        language = language_menu.get()

        language_codes = {
            "English": "en",
            "Hindi": "hi",
            "Telugu": "te"
        }

        selected_speed = speed_menu.get()

        speech = gTTS(
           text=text,
        lang=language_codes[language],
           slow=(selected_speed == "Slow")
        )
        pygame.mixer.music.stop()
        pygame.mixer.music.unload()
        speech.save("speech_new.mp3")
        pygame.mixer.music.load("speech_new.mp3")
        pygame.mixer.music.play()
        status.configure(text="Playing audio...")

    except Exception as error:
        status.configure(text=f"Error:{error}")
        print("Actual error:",error)
  # Clear Text function and button
def clear_text():
    text_box.delete("1.0", "end")
    status.configure(text="Text cleared!")


clear_button = ctk.CTkButton(
    main_frame,
    text="Clear Text",
    width=180,
    height=40,
    command=clear_text
)
clear_button.pack(pady=8)     
# Speak button
speak_button = ctk.CTkButton(
    main_frame,
    text="Speak",
    width=180,
    height=45,
    corner_radius=12,
    command=speak_text
)
speak_button.pack(pady=8)
def save_audio():
    if os.path.exists("speech_new.mp3"):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".mp3",
            filetypes=[("MP3 Audio", "*.mp3")],
            title="Save Audio File"
        )

        if file_path:
            import shutil
            shutil.copy("speech_new.mp3", file_path)
            status.configure(text="Audio saved successfully!")
    else:
        status.configure(text="Please click Speak first!")


save_button = ctk.CTkButton(
    main_frame,
    text="Save Audio",
    width=180,
    height=40,
    command=save_audio
)
save_button.pack(pady=8)
# Audio control buttons
control_frame = ctk.CTkFrame(main_frame)
control_frame.pack(pady=5)

pause_button = ctk.CTkButton(
    control_frame,
    text="Pause",
    width=120,
    command=lambda: pygame.mixer.music.pause()
)
pause_button.pack(side="left", padx=8)

resume_button = ctk.CTkButton(
    control_frame,
    text="Resume",
    width=120,
    command=lambda: pygame.mixer.music.unpause()
)
resume_button.pack(side="left", padx=8)

stop_button = ctk.CTkButton(
    control_frame,
    text="Stop",
    width=120,
    command=lambda: pygame.mixer.music.stop()
)
stop_button.pack(side="left", padx=8)
# Status
status = ctk.CTkLabel(
    main_frame,
    text="Ready to create your audio",
    font=("Arial", 13)
)
status.pack(pady=2)

app.mainloop()