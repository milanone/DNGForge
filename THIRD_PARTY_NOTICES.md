# Third-party components of the Windows executable

DNGForge itself is MIT licensed (`LICENSE`). The Windows build also contains the components below,
each under its own license. The full license texts are in the `licenses` folder next to
`DNGForge.exe` (and, for exiftool, in `_internal/exiftool/exiftool_files`).

| Component | License | Source |
|---|---|---|
| Qt 6 and PySide6 / shiboken6 6.9.1 | LGPL-3.0 | https://download.qt.io/official_releases/ and https://code.qt.io/cgit/pyside/pyside-setup.git/ |
| Lensfun library (lensfunpy) | LGPL-3.0 | https://github.com/lensfun/lensfun |
| Lensfun lens database | CC BY-SA 3.0 | https://github.com/lensfun/lensfun/tree/master/data/db |
| GLib, libintl, libiconv (used by Lensfun) | LGPL-2.1 or later | https://gitlab.gnome.org/GNOME/glib |
| PCRE2 | BSD-3-Clause | https://github.com/PCRE2Project/pcre2 |
| LibRaw (through rawpy) | LGPL-2.1 or CDDL-1.0 | https://www.libraw.org/ |
| exiftool, with Strawberry Perl | GPL-1.0-or-later or Artistic | https://exiftool.org/ |
| Python 3.13, with OpenSSL, libffi, zlib, xz, bzip2 | PSF License and the licenses of each library | https://www.python.org/downloads/source/ |
| Tcl/Tk | Tcl/Tk license | https://www.tcl-lang.org/ |
| NumPy, with OpenBLAS | BSD-3-Clause | https://github.com/numpy/numpy |
| OpenCV | Apache-2.0 | https://github.com/opencv/opencv-python |
| Pillow | MIT-CMU | https://github.com/python-pillow/Pillow |
| rawpy, lensfunpy, PyYAML, charset-normalizer | MIT | https://github.com/letmaik/rawpy |
| Send2Trash, PyExifTool (under its BSD license) | BSD-3-Clause | https://github.com/arsenetar/send2trash |
| PyInstaller bootloader | GPL-2.0 with the bootloader exception | https://github.com/pyinstaller/pyinstaller |

## LGPL libraries

Qt, PySide6, Lensfun, GLib, libintl, libiconv and LibRaw are used by DNGForge and are covered by
the GNU Lesser General Public License. They are separate DLL files under `_internal`, which can be
replaced with interface-compatible versions. DNGForge can also be rebuilt from its source with a
modified library: `py build_exe.py OUTPUT_FOLDER`. Reverse engineering for debugging such
modifications is not restricted.

## Not included

Adobe DNG Converter is not part of this package and has to be installed from Adobe. DNGForge is
not affiliated with or endorsed by Adobe; Lightroom and Camera Raw are trademarks of Adobe.
