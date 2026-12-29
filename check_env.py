"""Environment check written for this project (the lecturer's starter kit was not available)."""
import importlib, shutil, sys
bad = [f"FIX: install {t}" for t in ("ffmpeg", "ffprobe", "git", "uv") if not shutil.which(t)]
for m in ("numpy", "scipy", "librosa", "soundfile", "matplotlib", "PIL", "bidi"):
    try: importlib.import_module(m)
    except Exception as e: bad.append(f"FIX: python package {m}: {e}")
print("\n".join(bad) if bad else f"Python {sys.version.split()[0]}, ffmpeg, git, uv, packages: ok\nREADY")
sys.exit(bool(bad))
