from pathlib import Path

downloads = Path(__file__).parent / "Downloads"
downloads.mkdir(exist_ok=True)

names = ["beach.jpg", "logo.PNG", "resume.pdf", "notes.txt",
         "clip.mp4", "backup.zip", "song.mp3", "voice_note.wav",
         "podcast.m4a", "ringtone.MP3"]

for name in names:
    (downloads / name).write_text(f"Sample file: {name}")

print("Sample folder ready:", downloads)