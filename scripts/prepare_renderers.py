#!/usr/bin/env python3
"""Prepare the pinned upstream CLI archives, Sparkle and their notices for build.sh."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tempfile
import urllib.request
from zipfile import ZipFile

# Product: (version, SHA-256 of its official macOS CLI ZIP, GitHub repository[, platform]).
# The platform names the ZIP: macos-universal unless given. From the universal archive, after the
# checksum, only the arm64 slice is kept; SolidCraft ships an arm64-only ZIP since 0.58.0.
# Always the latest release, pre-releases included, nightly builds excluded (Rules.md).
RENDERERS = {
    "figcraft": ("0.20.0", "18afa7cce8e246f7c4e243cb190f4238d6cf29cb74e49a9e9dde4afad6e589bd", "storytold/figcraft"),
    "designcraft": ("0.22.0", "f960151bfabac87b6aa413a7ebe92722127db3c9ce2d02b2b6353627ef0e5680", "storytold/designcraft"),
    "vectorcraft": ("0.25.3", "b5ade5891b24b27aed8a4f854d8a06fe95c24c2031d334a6e579f82bd0fc3631", "storytold/vectorcraft"),
    "texturecraft": ("0.7.3", "cd4c28da16e2b053eba2c0f7366bda4f060d00bf0d6fd7f5ace961f8339b7e42", "storytold/texturecraft"),
    "solidcraft": ("0.61.0", "87d700fcfe114ce76baea54491924a8eacd724251a8ad98221ec5cfe8d3963e8", "tangency-labs/solidcraft", "macos-aarch64"),
    "filmcraft": ("0.21.1", "97580c16a9ec5f45ca2748fd5d59d689317f947a4776b17a7e236401db877b75", "storytold/filmcraft"),
    "materialcraft": ("0.5.0", "8eb943f46ea2b32de7a54a8579f54fce3b4257cb09fc3c99fb34d786a9b75d0c", "storytold/materialcraft"),
    "effectcraft": ("0.26.0", "07bab56824ada3801cefee396beb901b275196fcbe9da80dc967744dc1703a90", "storytold/effectcraft"),
}
# Sparkle 2, the updater of the app: version, SHA-256 of its release archive, repository. Also at its
# latest release, pre-releases included.
SPARKLE = ("2.11.0-beta.2", "e3a3ba5ef2fce05757284b3fe16233e9c55959ea1dd6c3609837545211d8202b", "sparkle-project/Sparkle")


def checksum(path):
    result = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()



def thin_to_arm64(path):
    """Keep only the arm64 slice of a Mach-O, in place. Non-Mach-O files are left alone."""
    try:
        archs = subprocess.check_output(["lipo", "-archs", path], stderr=subprocess.DEVNULL, text=True).split()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return
    if "arm64" not in archs and "arm64e" not in archs:
        raise ValueError(f"{path} has no arm64 slice (archs: {' '.join(archs)})")
    if "x86_64" not in archs:
        return
    tmp = path.with_name(path.name + ".arm64")
    subprocess.run(["lipo", "-thin", "arm64", path, "-output", tmp], check=True)
    tmp.replace(path)


def thin_tree(root):
    for item in root.rglob("*"):
        if item.is_file() and not item.is_symlink():
            thin_to_arm64(item)


def prepare(output, archives, product, version, expected, repo, platform="macos-universal"):
    folder = f"{product}-cli-{version}-{platform}"
    filename = folder + ".zip"
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        scratch = Path(tmp)
        archive = archives / filename if archives else scratch / filename
        if not archives:
            url = f"https://github.com/{repo}/releases/download/v{version}/{filename}"
            with urllib.request.urlopen(url, timeout=120) as source, archive.open("wb") as target:
                shutil.copyfileobj(source, target)
        if checksum(archive) != expected:
            raise ValueError(f"Unexpected SHA-256 for {filename}")
        stage = scratch / product
        executable = product + "-cli"
        with ZipFile(archive) as bundle:
            for member in bundle.infolist():
                if member.is_dir():
                    continue
                relative = PurePosixPath(member.filename).relative_to(folder)
                if relative.is_absolute() or ".." in relative.parts:
                    raise ValueError(f"Unexpected member in {filename}")
                dest = (stage if str(relative) == executable else stage / "Notices") / relative
                dest.parent.mkdir(parents=True, exist_ok=True)
                with bundle.open(member) as source, dest.open("wb") as target:
                    shutil.copyfileobj(source, target)
        (stage / executable).chmod(0o755)
        thin_to_arm64(stage / executable)
        target = output / product
        if target.exists():
            # Re-running against a prepared directory is safe, and a directory that belongs to another
            # build is left untouched. One prepared before 0.5.0 may still hold a universal CLI: it is
            # compared through a thinned copy, and only replaced once it is known to be the same renderer.
            existing = scratch / "existing-cli"
            if (target / executable).is_file():
                shutil.copy2(target / executable, existing)
                thin_to_arm64(existing)
            paths = [item.relative_to(stage) for item in stage.rglob("*") if item.is_file()]
            def same(p):
                mine = existing if str(p) == executable else target / p
                return mine.is_file() and checksum(mine) == checksum(stage / p)
            if not all(same(p) for p in paths):
                raise ValueError(f"{target} contains a different renderer. Choose another output directory.")
            existing.replace(target / executable)
            (target / executable).chmod(0o755)
        else:
            stage.rename(target)
        print(f"{product} {version} verified", flush=True)


def prepare_sparkle(output, archives, version, expected, repo):
    """Sparkle.framework (arm64 slice), sign_update and generate_keys for scripts/release.sh, and the license."""
    filename = f"Sparkle-{version}.tar.xz"
    target = output / "sparkle"
    # The folder records the version and the SHA-256 of the archive it came from: a folder from another
    # archive, even of the same version, is never reused.
    stamp = f"{version}\n{expected}\n"
    if (target / "VERSION").is_file():
        if (target / "VERSION").read_text() != stamp:
            raise ValueError(f"{target} contains another Sparkle. Choose another output directory.")
        print(f"sparkle {version} verified", flush=True)
        return
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        scratch = Path(tmp)
        archive = archives / filename if archives else scratch / filename
        if not archives:
            url = f"https://github.com/{repo}/releases/download/{version}/{filename}"
            with urllib.request.urlopen(url, timeout=120) as source, archive.open("wb") as target_file:
                shutil.copyfileobj(source, target_file)
        if checksum(archive) != expected:
            raise ValueError(f"Unexpected SHA-256 for {filename}")
        stage = scratch / "sparkle"
        stage.mkdir()
        # bsdtar keeps the framework's symbolic links.
        subprocess.run(["tar", "-xf", archive, "-C", stage, "./Sparkle.framework", "./bin/sign_update",
                        "./bin/generate_keys", "./LICENSE"], check=True)
        (stage / "VERSION").write_text(stamp)
        thin_tree(stage)
        stage.rename(target)
    print(f"sparkle {version} verified", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--archives", type=Path, help="Use downloaded ZIPs, with their original filenames.")
    parser.add_argument("--list", action="store_true", help="Print the renderer names, one per line, for build.sh.")
    options = parser.parse_args()
    if options.list:
        print("\n".join(RENDERERS))
        raise SystemExit
    if options.output is None:
        parser.error("the output directory is required")
    options.output.mkdir(parents=True, exist_ok=True)
    for name, entry in RENDERERS.items():
        prepare(options.output, options.archives, name, *entry)
    prepare_sparkle(options.output, options.archives, *SPARKLE)
