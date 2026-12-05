"""Rebuild the current Pipole backyard and playroom sources with Blender."""
import argparse
from pathlib import Path
import subprocess


REPO = Path(__file__).resolve().parents[1]
EPISODE = REPO / "episodes" / "ep-001"
PROXIES = REPO / "episodes" / "prototype-001" / "scenes" / "sc-010"
PLAYROOM = REPO / "assets" / "environments" / "build_playroom.py"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", default="blender", help="Blender executable or full path")
    parser.add_argument("--output", type=Path, default=REPO / "build" / "locations")
    parser.add_argument("--threads", type=int, default=8)
    parser.add_argument("--only", choices=("both", "yard", "playroom"), default="both")
    parser.add_argument("--render", action="store_true", help="Also render the review stills")
    args = parser.parse_args()
    output = args.output.resolve()
    if args.threads < 1:
        parser.error("--threads must be at least 1")

    def run(script, destination, *script_args, source=None, render=False):
        destination.mkdir(parents=True, exist_ok=True)
        command = [args.blender, "-b"]
        if source is not None:
            command.append(str(source))
        command += ["-t", str(args.threads), "--python-exit-code", "1", "-P", str(script),
                    "--", str(destination), *map(str, script_args)]
        if not render:
            command.append("--blend-only")
        subprocess.run(command, cwd=REPO, check=True)

    products = []
    if args.only in ("both", "yard"):
        steps = output / "_yard_build"
        yard = output / "yard"
        run(EPISODE / "build_yard_story_zones.py", steps)
        run(EPISODE / "build_yard_walkthrough.py", steps,
            source=steps / "Pipole_Quintal_Manha.blend")
        run(EPISODE / "apply_yard_look.py", yard, source=steps / "Pipole_Passeio_Quintal.blend",
            render=args.render)
        products.append(yard / "Pipole_Passeio_Cores_Vivas.blend")
    if args.only in ("both", "playroom"):
        room = output / "playroom"
        run(PLAYROOM, room, PROXIES, render=args.render)
        products.append(room / "Pipole_Quarto_de_Brincar.blend")

    for product in products:
        if not product.is_file() or not product.stat().st_size:
            raise SystemExit(f"Missing Blender source: {product}")
        print(product)


if __name__ == "__main__":
    main()
