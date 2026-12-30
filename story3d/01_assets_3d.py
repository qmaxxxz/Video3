import os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(BASE, ".."))
sys.path.append(ROOT)

ASSETS_DIR = os.path.join(BASE, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

def generate_from_image(image_path, output_glb):
    from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline
    pipe = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
        "tencent/Hunyuan3D-2", device="cuda"
    )
    mesh = pipe(image=image_path)[0]
    mesh.export(output_glb)
    print("[OK]", output_glb)

if __name__ == "__main__":
    print("Letakkan gambar referensi di story3d/refs/ lalu panggil generate_from_image().")
