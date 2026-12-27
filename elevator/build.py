"""Compile against an existing Java 1.21.1 Fabric installation. No game library is distributed."""
from pathlib import Path
import argparse, os, subprocess, zipfile, urllib.request

home = Path(__file__).resolve().parent
output = home.parent / "work" / "modbuild"
output.mkdir(exist_ok=True, parents=True)
YARN = "net/fabricmc/yarn/1.21.1+build.3/yarn-1.21.1+build.3-v2.jar"
TR = "net/fabricmc/tiny-remapper/0.10.4/tiny-remapper-0.10.4-fat.jar"


def maven(filename, artifact):
    out = output / filename
    if not out.exists():
        request = urllib.request.Request("https://maven.fabricmc.net/" + artifact,
                                         headers={"User-Agent": "TsinghuaCampusBuilder"})
        with urllib.request.urlopen(request, timeout=60) as response:
            out.write_bytes(response.read())
    return out


def convert(src, out, begin="intermediary", end="named", libs=()):
    subprocess.run(["java", "-XX:ActiveProcessorCount=4", "-Xmx1500m", "-jar", str(output / "remap.jar"),
                    str(src), str(out), str(output / "yarn.tiny"), begin, end, *map(str,libs),
                    "--ignoreConflicts"], check=True)


def build(mc):
    maven("remap.jar", TR)
    mapping = maven("yarn.jar", YARN)
    with zipfile.ZipFile(mapping) as jar:
        (output / "yarn.tiny").write_bytes(jar.read("mappings/mappings.tiny"))
    loader = sorted((mc / "libraries/net/fabricmc/fabric-loader").rglob("fabric-loader-*.jar"))[-1]
    game = sorted((mc / ".fabric/remappedJars").glob("minecraft-1.21.1-*/client-intermediary.jar"))[-1]
    inputs = [("game",game)]
    for name, pattern in (("base","fabric-api-base-*"),("events","fabric-lifecycle-events-v1-*")):
        inputs.append((name,sorted((mc / ".fabric/processedMods").glob(pattern+".jar"))[-1]))
    libs = []
    for name,path in inputs:
        dest = output / (name+".jar")
        if not dest.exists() or path.stat().st_mtime>dest.stat().st_mtime:
            convert(path,dest)
        libs.append(dest)
    dependencies = [loader] + [p for p in (mc / "libraries").rglob("*.jar")
                                if all(n not in p.name for n in ("natives","intermediary","sources"))]
    cp = os.pathsep.join(f.as_posix() for f in libs+dependencies)
    classes = output / "classes"
    classes.mkdir(exist_ok=True)
    java = home / "src/main/java/org/tsinghuamap/lift/CampusLifts.java"
    args = output / "javac.args"
    args.write_text(f'-encoding UTF-8 --release 21 -proc:none -cp "{cp}" -d "{classes.as_posix()}"\n',
                    encoding="utf8")
    subprocess.run(["javac", "@"+str(args), str(java), str(java.with_name("LiftPanel.java"))],check=True)
    named = output / "campus-named.jar"
    with zipfile.ZipFile(named, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for path in classes.rglob("*.class"):
            z.write(path,path.relative_to(classes).as_posix())
    convert(named,output/"campus-mapped.jar","named","intermediary",libs+dependencies)
    target = home.parent/"releases"/"Tsinghua-Lifts-1.1.1-fabric-1.21.1.jar"
    target.parent.mkdir(exist_ok=True,parents=True)
    with zipfile.ZipFile(target,"w",compression=zipfile.ZIP_DEFLATED) as out:
        with zipfile.ZipFile(output/"campus-mapped.jar") as src:
            for entry in src.namelist():
                if entry.endswith(".class"):
                    out.writestr(entry,src.read(entry))
        for f in ("fabric.mod.json","shafts.tsv","shafts-v1.tsv","shafts-v11.tsv"):
            out.write(home/"src/main/resources"/f,f)
        out.write(home.parent/"LICENSE","LICENSE")
    print("Lift mod:",target.name,target.stat().st_size,"bytes")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", type=Path, help="Fabric game folder, after one launch with Fabric API installed")
    build(parser.parse_args().game.resolve())
