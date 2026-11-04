#!/usr/bin/env python3
"""
Mochi Build & Development Pipeline
Manages compiling the C launcher, syncing mod files, and packaging release distributions.
"""

import argparse
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "src"
LAUNCHER_SRC = SRC_DIR / "launcher" / "launcher.c"
RC_SRC = SRC_DIR / "launcher" / "app.rc"
MOD_DIR = SRC_DIR / "mod"
TOOLS_DIR = ROOT / "tools"
BUILD_DIR = ROOT / "build"
DIST_DIR = ROOT / "dist"

EXTRACTED_DIR = ROOT / "Mochi.exe_extracted"
EXTRACTED_SRC = ROOT / "extracted_src"
MODEL_DIR = ROOT / "model"


def run_cmd(cmd, cwd=None):
    print(f"[CMD] {' '.join(str(c) for c in cmd)}")
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[ERROR] Failed: {res.stderr}")
        sys.exit(res.returncode)
    return res.stdout


def sync_mod_to_runtime(target_extracted, target_src):
    """Sync src/mod files into runtime directory."""
    print("[SYNC] Syncing mod files to runtime...")
    # 1. sync run.pyw
    src_run = MOD_DIR / "run.pyw"
    if src_run.exists():
        shutil.copy2(src_run, target_extracted / "run.pyw")
        print(f"  -> Copied {src_run.name} to {target_extracted}")

    # 2. sync pet/*.py
    src_pet = MOD_DIR / "pet"
    if src_pet.exists():
        dest_pet1 = target_extracted / "pet"
        dest_pet2 = target_src / "pet"
        dest_pet1.mkdir(parents=True, exist_ok=True)
        dest_pet2.mkdir(parents=True, exist_ok=True)

        for py_file in src_pet.glob("*.py"):
            shutil.copy2(py_file, dest_pet1 / py_file.name)
            shutil.copy2(py_file, dest_pet2 / py_file.name)
            print(f"  -> Synced pet/{py_file.name}")


def compile_launcher(output_exe, icon_rc=RC_SRC):
    """Compile C launcher using gcc and windres."""
    print(f"[BUILD] Compiling launcher -> {output_exe}...")
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    res_obj = BUILD_DIR / "app.res.o"

    # Windres resource compile
    run_cmd(["windres.exe", str(icon_rc), "-O", "coff", "-o", str(res_obj)], cwd=icon_rc.parent)

    # GCC compile & link
    compile_cmd = [
        "gcc.exe",
        "-mwindows",
        "-O2",
        "-s",
        str(LAUNCHER_SRC),
        str(res_obj),
        "-o",
        str(output_exe),
    ]
    run_cmd(compile_cmd)
    print(f"[OK] Successfully built {output_exe.name} ({output_exe.stat().st_size:,} bytes)")


def build_dev():
    """Update development environment in-place."""
    sync_mod_to_runtime(EXTRACTED_DIR, EXTRACTED_SRC)
    dev_exe = ROOT / "Mochi_dev.exe"
    try:
        compile_launcher(dev_exe)
        # Try to update Mochi_new.exe if not locked
        mochi_new = ROOT / "Mochi_new.exe"
        try:
            shutil.copy2(dev_exe, mochi_new)
        except PermissionError:
            print("[INFO] Mochi_new.exe is currently running. Updated Mochi_dev.exe instead.")
    except Exception as e:
        print(f"[ERROR] Dev compile failed: {e}")
    print("\n[DONE] Dev environment updated! Test executable: Mochi_dev.exe or Mochi_new.exe")


def build_release(version_tag, create_zip=True):
    """Assemble a standalone distribution directory for the specified version."""
    version_dir = DIST_DIR / f"v{version_tag}"
    print(f"\n==========================================")
    print(f" Building Release: {version_tag}")
    print(f" Target Directory: {version_dir}")
    print(f"==========================================")

    if version_dir.exists():
        print(f"[WARN] Overwriting existing release folder: {version_dir}")
        shutil.rmtree(version_dir)
    version_dir.mkdir(parents=True, exist_ok=True)

    # 1. Copy runtime bases
    print("[1/5] Staging runtime base...")
    shutil.copytree(EXTRACTED_DIR, version_dir / "Mochi.exe_extracted", ignore=shutil.ignore_patterns("__pycache__", "pet.log"))
    shutil.copytree(EXTRACTED_SRC, version_dir / "extracted_src", ignore=shutil.ignore_patterns("__pycache__"))

    # 2. Copy configs & root assets
    print("[2/5] Staging configurations...")
    if (ROOT / "qt.conf").exists():
        shutil.copy2(ROOT / "qt.conf", version_dir / "qt.conf")

    # 3. Copy models
    if MODEL_DIR.exists():
        print("[3/5] Staging models & art...")
        shutil.copytree(MODEL_DIR, version_dir / "model", ignore=shutil.ignore_patterns("__pycache__"))

    # 4. Inject Mod code
    print("[4/5] Injecting mod code...")
    sync_mod_to_runtime(version_dir / "Mochi.exe_extracted", version_dir / "extracted_src")

    # 5. Compile Launcher
    print("[5/5] Compiling release launcher...")
    release_exe = version_dir / "Mochi.exe"
    compile_launcher(release_exe)

    # 6. Optional zip package
    if create_zip:
        zip_path = DIST_DIR / f"Mochi-v{version_tag}-windows-x64.zip"
        print(f"[ZIP] Creating archive: {zip_path.name}...")
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for root, _, files in os.walk(version_dir):
                for f in files:
                    full_p = Path(root) / f
                    rel_p = full_p.relative_to(version_dir)
                    zf.write(full_p, arcname=str(rel_p))
        print(f"[OK] Release package created: {zip_path} ({zip_path.stat().st_size:,} bytes)")

    print(f"\n[SUCCESS] Release v{version_tag} built successfully!")


def main():
    parser = argparse.ArgumentParser(description="Mochi Build Script")
    parser.add_argument("--dev", action="store_true", help="Sync mod files and compile Mochi_new.exe for local dev")
    parser.add_argument("--release", action="store_true", help="Build a full release directory in dist/")
    parser.add_argument("--version", default="1.1.0-khabanh", help="Version tag for release (e.g. 1.1.0-khabanh)")
    parser.add_argument("--no-zip", action="store_true", help="Skip creating zip archive on release")

    args = parser.parse_args()

    if args.release:
        build_release(args.version, create_zip=not args.no_zip)
    else:
        # Default action is dev mode
        build_dev()


if __name__ == "__main__":
    main()
