import os, json, subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE, "clips")
AUDIO_DIR = os.path.join(BASE, "audio")
FINAL = os.path.join(BASE, "final_story_3d.mp4")

with open(os.path.join(BASE, "story.json"), encoding="utf-8") as f:
    story = json.load(f)

concat_list = os.path.join(BASE, "concat.txt")
with open(concat_list, "w", encoding="utf-8") as f:
    for sc in story["scenes"]:
        f.write(f"file '{os.path.join(OUT_DIR, sc['id'] + '.mp4')}'\n")

silent_video = os.path.join(BASE, "video_only.mp4")
subprocess.run([
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_list,
    "-c", "copy", silent_video
], check=True)

audio_list = os.path.join(BASE, "audio_concat.txt")
with open(audio_list, "w", encoding="utf-8") as f:
    for sc in story["scenes"]:
        f.write(f"file '{os.path.join(AUDIO_DIR, sc['id'] + '.mp3')}'\n")

full_audio = os.path.join(BASE, "narasi_full.mp3")
subprocess.run([
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", audio_list,
    "-c:a", "libmp3lame", full_audio
], check=True)

subprocess.run([
    "ffmpeg", "-y", "-i", silent_video, "-i", full_audio,
    "-c:v", "copy", "-c:a", "aac", "-shortest", FINAL
], check=True)

print("[FINAL]", FINAL)
