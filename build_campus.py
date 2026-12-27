"""Build an original campus world in work/Tsinghua. Never touches a Minecraft installation."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "work" / "Tsinghua"
WORLD_FILE = "Tsinghua-University-Java-1.21.1.zip"


def call(module, *args):
    print(">", module, *args, flush=True)
    subprocess.run([sys.executable, "-u", "engine/" + module + ".py", *args], check=True)


def export_world():
    if any((OUT / entry).exists() for entry in ("session.lock", "playerdata", "level.dat_old")):
        raise SystemExit("Keep played worlds in a saves folder. Use a fresh checkout to build.")
    call("build")
    call("nbtworld")
    call("models")
    shutil.copyfile("data/world-icon.png", OUT / "icon.png")


def read_world():
    call("reopen")
    for name in ("doors2", "levels2", "walk", "lift_access", "alignment", "class_routes"):
        call(name, "exported")


def furniture():
    call("furniture_variant")
    call("reopen", "furniture")
    call("seats_read")
    call("seat_points")


def package_world(OUT, folder, world_file):
    if (OUT / "session.lock").exists() or (OUT / "playerdata").exists():
        raise SystemExit("Package a clean export, never a played save.")
    target = ROOT / "releases" / world_file
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8) as z:
        for subdir in ("data", "datapacks/Qinghua", "entities", "region"):
            for f in sorted((OUT / subdir).rglob("*")):
                if f.is_file() and f.suffix in {".dat", ".mcfunction", ".json", ".mcmeta", ".mca"}:
                    z.write(f, folder + "/" + f.relative_to(OUT).as_posix())
        for f in ("level.dat", "resources.zip", "icon.png"):
            z.write(OUT / f, folder + "/" + f)
        for f in ("CREDITS.md", "PLAY.md"):
            if Path(f).is_file():
                z.write(f, folder + "/" + f)
    # Resolve the same root folder that the launcher will display after extraction.
    with zipfile.ZipFile(target) as archive:
        members = archive.namelist()
        required = ("level.dat", "resources.zip", "data/idcounts.dat", "region/r.0.0.mca",
                    "datapacks/Qinghua/pack.mcmeta", "datapacks/Qinghua/data/qinghua/function/guide.mcfunction")
        if any(not name.startswith(folder + "/") for name in members) or any(
                folder + "/" + name not in members for name in required):
            raise RuntimeError("The archive must open as one complete world folder.")
    print("World archive", target.name, target.stat().st_size, "bytes", flush=True)


def package():
    package_world(OUT, "Tsinghua", WORLD_FILE)


def package_furniture():
    package_world(ROOT / "work" / "Furnished", "Tsinghua_Furniture", "Tsinghua-University-Furniture-1.21.1.zip")


def renderer():
    compiler = Path(shutil.which("g++") or "g++").resolve()
    env = os.environ.copy()
    env["PATH"] = str(compiler.parent) + os.pathsep + env["PATH"]
    subprocess.run([str(compiler), "-std=c++17", "-O3", "-fopenmp", "-ffast-math", "-march=native", "-static", "engine/render.cpp",
                    "-o", "work/view.exe"], check=True, env=env)
    subprocess.run([str(compiler), "-std=c++17", "-O3", "-fopenmp", "-ffast-math", "-march=native", "-static",
                    "engine/sightlines.cpp", "-o", "work/sight.exe"], check=True, env=env)
    subprocess.run([str(compiler), "-std=c++17", "-O3", "-static", "engine/footways.cpp", "-o", "work/footways.exe"], check=True, env=env)
    call("tour")


def guide():
    renderer()
    call("class_camera")
    call("roomviews", "render", "guide", "redo")
    call("tour", "thumb", "pano", "redo")
    call("air")
    call("air", "pano")
    call("entrance_views", "plan", "render", "redo")
    call("fronts","plan")
    call("sightlines")
    call("fronts")
    call("footways", "standard")
    if (ROOT / "work/furniture_reopened.npy").is_file():
        call("footways", "furniture")
    for name in ("audit", "cartography", "printmap", "plan_layers", "pages", "bind", "approach_map"):
        call(name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("steps", metavar="step", nargs="+", choices=["world", "read", "furniture", "furniture_zip", "zip", "renderer", "guide", "movie"])
    args = parser.parse_args()
    os.chdir(ROOT)
    os.environ.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", OPENBLAS_NUM_THREADS="1")
    for folder in ("work", "releases", "previews", "audit"):
        Path(folder).mkdir(exist_ok=True)
    actions = {"furniture": furniture, "furniture_zip": package_furniture, "world": export_world, "read": read_world, "zip": package, "renderer": renderer,
               "guide": guide, "movie": lambda: call("campus_movie", "render")}
    for name in args.steps:
        actions[name]()


if __name__ == "__main__":
    main()
