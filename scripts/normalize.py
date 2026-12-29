"""clips/*.mp4 -> clips_norm/*.mp4: 1280x720 (fill-crop), 30 fps, H.264 yuv420p, no audio."""
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VF = ("scale=1280:720:force_original_aspect_ratio=increase:flags=lanczos,"
      "crop=1280:720,setsar=1,fps=30,format=yuv420p")
# a vertical clip: the running boy and the sunset stay whole; the sides are the same picture, blurred, with a soft edge
SPECIAL = {"22.mp4": "trim=start=1.3:end=6,setpts=PTS-STARTPTS,crop=iw:ih*0.58:0:'ih*(0.36+0.018*t)',eq=gamma=1.55:saturation=1.15,split[a][b];"
                     "[a]scale=1280:720,gblur=sigma=130:sigmaV=14[bg];"
                     "[b]scale=-2:720:flags=lanczos,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(X,W-1-X)/110)'[fg];"
                     "[bg][fg]overlay=(W-w)/2:0,setsar=1,fps=30,format=yuv420p"}
OUT = Path("clips_norm")


def one(src):
    dst = OUT / src.name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-an", "-vf", SPECIAL.get(src.name, VF),
                    "-c:v", "libx264", "-crf", "18", "-preset", "fast", str(dst)], check=True)
    info = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_aspect_ratio",
         "-of", "json", str(dst)], capture_output=True, text=True, check=True).stdout)
    return tuple(tuple(sorted(s.items())) for s in info["streams"])


OUT.mkdir(exist_ok=True)
files = sorted(Path("clips").glob("*.mp4"))
with ThreadPoolExecutor(3) as pool:
    specs = set(pool.map(one, files))
print(f"normalized {len(files)} clips, distinct formats: {len(specs)}")
