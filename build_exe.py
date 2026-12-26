"""Build the Windows executable of DNGForge with PyInstaller (one folder, exiftool included).

    py build_exe.py OUTPUT_FOLDER

Adobe DNG Converter is not included and has to be installed separately.
"""
import os
import shutil
import sys
import tempfile
from importlib import metadata
from pathlib import Path

import PyInstaller.__main__

HERE = Path(__file__).resolve().parent

# Collected by PyInstaller but never used. Qt Virtual Keyboard is GPL only, so it must not be
# shipped; the others come with it or add an FFmpeg build that DNGForge does not need.
UNUSED = ("PySide6/Qt6VirtualKeyboard.dll", "PySide6/plugins/platforminputcontexts",
          "PySide6/Qt6Qml*.dll", "PySide6/Qt6Quick.dll", "PySide6/Qt6Pdf.dll",
          "PySide6/plugins/imageformats/qpdf.dll", "cv2/opencv_videoio_ffmpeg*.dll")

# Packages whose own license files go into the licenses folder of the build.
LICENSED = ("rawpy", "numpy", "opencv-python", "pillow", "lensfunpy", "Send2Trash", "PyExifTool",
            "PyYAML", "charset-normalizer", "pyinstaller")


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
    finish(Path(sys.argv[1]) / "DNGForge")


def finish(app):
    """Remove the unused libraries and put the license texts next to the executable."""
    for pattern in UNUSED:
        for path in (app / "_internal").glob(pattern):
            shutil.rmtree(path) if path.is_dir() else path.unlink()
    for name in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
        shutil.copy(HERE / name, app / name)
    licenses = app / "licenses"
    shutil.copytree(HERE / "licenses", licenses)
    shutil.copy(Path(sys.base_prefix) / "LICENSE.txt", licenses / "Python.txt")
    shutil.copy(app / "_internal/_tk_data/license.terms", licenses / "Tcl-Tk.txt")
    for package in LICENSED:
        for file in metadata.distribution(package).files:
            if file.parent.name.endswith(".dist-info") or file.parent.name == "licenses":
                if file.name.upper().startswith(("LICENSE", "COPYING")):
                    (licenses / package).mkdir(exist_ok=True)
                    shutil.copy(file.locate(), licenses / package / file.name)


if __name__ == "__main__":
    main()
