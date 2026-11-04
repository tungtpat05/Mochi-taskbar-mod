"""Start the desktop cat (no console window when launched with pythonw or as Mochi.exe)."""
import os
import sys
from pathlib import Path

base = Path(__file__).resolve().parent

# Ensure Qt plugin path and DLL directories
pyside_dir = base / 'PySide6'
plugins_dir = pyside_dir / 'plugins'
if plugins_dir.exists():
    os.environ['QT_PLUGIN_PATH'] = str(plugins_dir)

qml_dir = pyside_dir / 'qml'
if qml_dir.exists():
    os.environ['QML2_IMPORT_PATH'] = str(qml_dir)

if hasattr(os, 'add_dll_directory'):
    for d in (base, pyside_dir, base / 'shiboken6', plugins_dir / 'platforms'):
        if d.exists():
            try:
                os.add_dll_directory(str(d))
            except Exception:
                pass

if sys.stderr is None:
    if getattr(sys, 'frozen', False):
        folder = Path(os.environ.get('APPDATA', str(Path.home()))) / 'Mochi'
    else:
        folder = Path(__file__).resolve().parent
    folder.mkdir(parents=True, exist_ok=True)
    log = open(folder / 'pet.log', 'a', encoding='utf-8', buffering=1)
    sys.stderr = log
    sys.stdout = log

# Install Kha Banh video model extension
try:
    import pet.khabanh
    pet.khabanh.install()
except Exception as e:
    import traceback
    traceback.print_exc()

from pet.app import main
sys.exit(main())
