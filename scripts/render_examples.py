"""Render the two synthetic subtitle examples with FFmpeg and libass."""

import argparse
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
SAMPLES = (
    ("tamako-glow-2-layer", "preview-tamako-glow", "1.00"),
    ("kyoukai-phase-color-snippets", "preview-kyoukai-phase", "0.80"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New folder for the PNG previews")
    out = parser.parse_args().output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    for sample, preview, seconds in SAMPLES:
        source = f"examples/effects/{sample}.ass"
        destination = out / f"{preview}.png"
        # Seek on the output so libass sees the elapsed time inside the event.
        subprocess.run([
            "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-n",
            "-f", "lavfi", "-i", "color=c=0x152231:s=1920x1080:r=100:d=1.1",
            "-vf", f"ass={source},crop=1920:240:0:840,scale=1280:160",
            "-ss", seconds, "-frames:v", "1", str(destination),
        ], cwd=ROOT, check=True)
        print(destination)


if __name__ == "__main__":
    main()
