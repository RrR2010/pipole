"""Build the approved EP-001 V3.3 animatic sources and optional review encode."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", default="blender")
    parser.add_argument("--output", type=Path, default=ROOT / "build" / "ep001_v33")
    parser.add_argument("--threads", type=int, default=8)
    parser.add_argument("--audio", action="store_true", help="Generate scratch voices and music")
    parser.add_argument("--render", action="store_true", help="Render frames and encode review MP4")
    args = parser.parse_args()
    if args.threads < 1:
        parser.error("--threads must be positive")
    dest = args.output.resolve()
    base = dest / "_base"
    base.mkdir(parents=True, exist_ok=True)
    if (HERE / "captions.srt").resolve() == (dest / "captions.srt").resolve():
        parser.error("--output must not be the source directory")
    def run(cmd, cwd=ROOT):
        subprocess.run(list(map(str, cmd)), cwd=cwd, check=True)
    def blender(script, *params, source=None):
        command = [args.blender, "-b"]
        if source:
            command.append(source)
        run([*command, "-t", args.threads, "--python-exit-code", 1, "-P", HERE / script,
             "--", *params])
    blender("build_base.py", base, ROOT, "--blend-only")
    blender("choreography.py", dest, "--blend-only", source=base / "Pipole_EP001_Animatic_V3.blend")
    scene = dest / "Pipole_EP001_Animatic_V3_3.blend"
    blender("verify_v33.py", source=scene)
    shutil.copyfile(HERE / "captions.srt", dest / "captions.srt")
    if args.audio or args.render:
        run([sys.executable, HERE / "base_audio.py", base])
        run([sys.executable, HERE / "audio.py", base, dest])
    if args.render:
        (dest / "frames").mkdir(exist_ok=True)
        run([args.blender, "-b", scene, "-t", args.threads, "-o", "//frames/ep01_", "-a"])
        video_filter = (
            "nlmeans=s=9:p=5:r=11:pc=3:rc=7,hqdn3d=3.8:2.7:3.1:2.1,"
            "fade=t=in:st=0:d=0.32,fade=t=out:st=89.07:d=0.40,fps=24,"
            "subtitles=captions.srt:force_style='FontName=DejaVu Sans,FontSize=17,"
            "Bold=1,Outline=1.2,Shadow=0,MarginV=14',format=yuv420p"
        )
        run(["ffmpeg", "-v", "error", "-y", "-framerate", 6, "-start_number", 1,
             "-i", "frames/ep01_%04d.png", "-i", "EP001_v3_3_mix_guia.wav", "-vf", video_filter,
             "-c:v", "libx264", "-crf", 19, "-c:a", "aac", "-b:a", "112k",
             "-shortest", "-movflags", "+faststart", "Pipole_EP001_Animatic_V3_3.mp4"], cwd=dest)
    print(scene)


if __name__ == "__main__":
    main()
