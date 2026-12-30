import asyncio, os, json
import edge_tts

BASE = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(BASE, "audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

async def buat_suara(teks, output_mp3, voice="id-ID-ArdiNeural"):
    communicate = edge_tts.Communicate(teks, voice)
    await communicate.save(output_mp3)

async def main():
    with open(os.path.join(BASE, "story.json"), encoding="utf-8") as f:
        story = json.load(f)
    for sc in story["scenes"]:
        out = os.path.join(AUDIO_DIR, f"{sc['id']}.mp3")
        await buat_suara(sc["narasi"], out)
        print("[TTS]", out)

if __name__ == "__main__":
    asyncio.run(main())
