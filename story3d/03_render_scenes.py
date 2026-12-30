import os, json, subprocess, asyncio
from playwright.async_api import async_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE, "clips")
os.makedirs(OUT_DIR, exist_ok=True)

async def render_scene(scene, fps, html_path):
    dur = scene["durasi"]
    total_frames = dur * fps
    clip_path = os.path.join(OUT_DIR, f"{scene['id']}.mp4")
    tmp_pattern = os.path.join(OUT_DIR, f"{scene['id']}_%05d.png")

    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--use-gl=egl"])
        page = await browser.new_page(viewport={"width": 1280, "height": 720})
        url = f"file://{html_path}?model={scene['model_3d']}&bg={scene['background']}"
        await page.goto(url)
        await page.wait_for_function("window.__ready === true", timeout=60000)

        for i in range(total_frames):
            t = i / max(1, total_frames - 1)
            await page.evaluate(f"window.renderAt({t})")
            await page.screenshot(path=tmp_pattern % i)

        await browser.close()

    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(fps), "-i", tmp_pattern,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", clip_path
    ], check=True)

    for f in os.listdir(OUT_DIR):
        if f.startswith(scene["id"] + "_") and f.endswith(".png"):
            os.remove(os.path.join(OUT_DIR, f))
    print("[CLIP]", clip_path)

async def main():
    with open(os.path.join(BASE, "story.json"), encoding="utf-8") as f:
        story = json.load(f)
    html_path = os.path.join(BASE, "scene_template.html")
    for sc in story["scenes"]:
        await render_scene(sc, story["fps"], html_path)

if __name__ == "__main__":
    asyncio.run(main())
