"""Build the Windows executable of DNGForge with PyInstaller (one folder, exiftool included).

    py build_exe.py OUTPUT_FOLDER

Adobe DNG Converter is not included and has to be installed separately.
"""
import os
import sys
import tempfile
from pathlib import Path

import PyInstaller.__main__

HERE = Path(__file__).resolve().parent


def find_exiftool_folder():
    """Folder of the official Windows exiftool package (exiftool.exe + exiftool_files)."""
    folder = Path(os.environ.get("EXIFTOOL_DIR") or Path.home() / "scoop/apps/exiftool/current")
    if not (folder / "exiftool.exe").is_file() or not (folder / "exiftool_files").is_dir():
        sys.exit(f"exiftool package not found in {folder}; set EXIFTOOL_DIR")
    return folder


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    exiftool = find_exiftool_folder()
    work = Path(tempfile.gettempdir()) / "dngforge_build"
    args = [
        str(HERE / "DNGForge.pyw"), "--noconfirm", "--windowed", "--name", "DNGForge",
        "--distpath", sys.argv[1], "--workpath", str(work), "--specpath", str(work),
        "--add-data", f"{HERE / 'dng_converter_gui.pyw'}{os.pathsep}.",
        "--add-data", f"{exiftool / 'exiftool.exe'}{os.pathsep}exiftool",
        "--add-data", f"{exiftool / 'exiftool_files'}{os.pathsep}exiftool/exiftool_files",
    ]
    # The batch converter is run from its source file, so its imports are invisible to PyInstaller.
    for module in ("tkinter", "tkinter.filedialog", "tkinter.font", "tkinter.messagebox",
                   "tkinter.scrolledtext", "tkinter.ttk"):
        args += ["--hidden-import", module]
    PyInstaller.__main__.run(args)


if __name__ == "__main__":
    main()
