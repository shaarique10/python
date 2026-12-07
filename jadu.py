# jadu.py
from pathlib import Path

try:
    from particle_assemble import render
except ModuleNotFoundError:
    render = None

BASE_DIR = Path(__file__).resolve().parent
IMAGE_PATH = BASE_DIR / "Aster.jpg"
VIDEO_PATH = BASE_DIR / "Aster_anim.mp4"

DATE = "November 09"
FLOWER = "Aster"
MEANING = "Why so upset"

if render is not None:
    if IMAGE_PATH.exists() and VIDEO_PATH.exists():
        render(str(IMAGE_PATH), str(VIDEO_PATH), mode="grow", rough=0.7, thresh=10)
    else:
        print("Missing required files:")
        if not IMAGE_PATH.exists():
            print(f" - {IMAGE_PATH}")
        if not VIDEO_PATH.exists():
            print(f" - {VIDEO_PATH}")
else:
    print("Missing dependency: particle_assemble. Install it or add the module to the project.")

print(f"{DATE} - Talk to me!")
print(f"Birth flower :  {FLOWER} ({MEANING})")


