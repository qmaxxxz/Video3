import subprocess, sys, os
BASE = os.path.dirname(os.path.abspath(__file__))
for script in ["02_narasi_tts.py", "03_render_scenes.py", "04_gabung_video.py"]:
    print("==>", script)
    subprocess.run([sys.executable, os.path.join(BASE, script)], check=True)
