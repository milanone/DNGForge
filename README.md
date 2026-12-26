# DNGForge

Non-destructive RAW editor for DNG files, in the style of Lightroom/Camera Raw: white balance,
tone curve, saturation/sharpness, radial and graduated filters, spot removal, lens correction,
crop/straighten, undo/redo, EXIF metadata panel, filmstrip gallery.

**Why**: a zero-cost alternative to a Lightroom subscription, not an alternative to Adobe as a
technology. DNGForge writes edits into the real Adobe `crs` XMP tags (Adobe DNG Converter is free,
unlike Lightroom) — a file processed here, opened in real Lightroom, comes out practically
identical and still fully editable, and vice versa. No external sidecar files: saving **always and
only** writes inside the DNG itself.

![DNGForge screenshot](screenshot.png)

## How it works

Every pixel shown or saved is rendered by **Adobe DNG Converter**, a required runtime dependency:
`DNGForge.pyw` only builds the editing XMP tags and hands them to the converter — it never touches
pixels directly.

One exception: the three local-adjustment tools — radial filter, graduated filter and spot
removal — aren't rendered by Adobe DNG Converter (unsupported by its CLI), so for those three
tools only, the app composites pixels locally (OpenCV/Pillow) on top of Adobe's own render.

## Download (Windows)

The [releases page](https://github.com/milanone/DNGForge/releases) has a zip with a ready-made
application: unpack it and start `DNGForge.exe`. Python and exiftool are included;
[Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html) (free) has
to be installed separately. The executable is not signed, so Windows SmartScreen may warn at the
first start (**More info → Run anyway**). Components and licenses: `THIRD_PARTY_NOTICES.md`.

## Requirements

To run from source:

- Python 3.10+ and the dependencies in `requirements.txt` (`pip install -r requirements.txt`)
- [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html)
  installed at the standard Windows path
- a real `exiftool` binary (not just the library) version ≥ 12.15

## Running

```
pythonw DNGForge.pyw [file.dng]
```

The (optional) argument loads a DNG on startup; it can also be a folder. At startup the filmstrip
shows the DNG files of that folder, of the given file's folder, or else of the working directory
(e.g. a file manager's current folder).

Only `.dng` files can be opened: saving rewrites the opened file in place, so camera raw files
(NEF, ...) are refused and are to be converted to DNG first (see the batch converter below).

## Main features

- English and Italian interface (View → Language, applied at the next start), batch converter included
- White balance: color picker on the raw sensor data, presets, colorimetric temperature/tint
- Basic corrections (exposure, contrast) and tone (highlights/shadows/whites/blacks) as
  independent panels — a Reset in one never touches the other
- "Eye Perception" one-click tone preset: perceptual dynamic-range compression paired with
  local contrast, a midtone curve and a targeted skin-tone correction, tuned for a natural
  (not flat) look straight out of the camera
- Custom tone curve, saturation, sharpness
- Radial and graduated filters, multi-region, with Lightroom/ACR-compatible XMP persistence
- Spot removal
- Lens correction (via `lensfunpy`)
- Crop and straighten
- Default-preview toggle to compare the current edit against the untouched starting point
- Undo/redo (20-state stack) + revert to last save
- Edit cache: switching between photos while working through a folder never loses unsaved
  adjustments, even without saving each one first
- Work over several sessions: at exit the cache (unsaved adjustments and previews) can be kept
  for the next session, in `%LOCALAPPDATA%\DNGForge\session`, or cleared. Unsaved adjustments stay
  provisional: only Save writes them into the DNG. The cache is written at exit, so a crash loses
  what was done since the program started
- EXIF metadata panel, filmstrip gallery to browse a folder, with a green/red dot on each
  thumbnail showing whether it's saved with edits or has changes still pending, and a
  right-click "Delete" that moves the file to the Recycle Bin
- Preview cache: going back to one of the last 50 photos viewed shows its preview without running
  Adobe DNG Converter again (it is rendered anew if the settings or the file have changed)
- Rotation by 90° left or right (Ctrl+[ and Ctrl+]) or by 180°, stored as the DNG's orientation
  tag, as Lightroom does: no pixel is touched. Photos shot in portrait open upright
- **Save All** (button, Ctrl+Shift+S or the thumbnail's right-click menu) saves every photo with
  unsaved changes, the ones with a red dot
- **Save DNG** from the File menu (Ctrl+S), from the button above the control panel, or by
  right-clicking a filmstrip thumbnail (saves that photo, then returns to the open one)
- Straightening without entering Crop: a Rotation slider, or **Straighten (draw line)** and a drag
  along something that should be horizontal or vertical (Esc cancels)
- Enter applies the crop being edited (in a number field it only confirms the typed value)
- Sliders from the keyboard: clicking a slider's name selects it without changing its value (the
  name turns red and underlined). Left/Right make fine steps, Down/Up coarse ones (Exposure 0.05 and
  0.5 EV, Temperature 10 and 100 K, Radius 0.1 and 0.5, every other slider 1 and 10)
- Copy/paste settings between photos
- RGB histogram, with shutter time, aperture, ISO and flash (yes/no) below it

## Save output

In lossless DNGs the tiny uncompressed thumbnail in the first image directory keeps showing the
photo as converted; the previews are updated.

The embedded preview is capped at 12 megapixels by default — large enough for full-screen
viewing and most prints, and crop-aware (a crop keeps native resolution up to that cap rather
than being additionally downscaled, but is never upscaled past what the sensor actually
captured). The original raw data inside the DNG is never touched or re-rendered by this cap;
Export Preview as JPEG always renders at full resolution regardless. Saving reuses a single
background `exiftool` process instead of spawning one per write, and writes exactly one
full-resolution embedded copy plus small thumbnails instead of duplicating the full-resolution
preview into every legacy preview slot a DNG can have.

## Batch RAW converter (`dng_converter_gui.pyw`)

A separate, standalone GUI for batch-converting a folder of NEF/DNG files — the step that
typically comes *before* editing in DNGForge itself (e.g. converting a card full of NEFs to DNG,
or producing delivery JPEGs from already-edited DNGs). It opens in its own window, either from
DNGForge (**Batch RAW Converter…**, the button above the control panel or the File menu entry) or
on its own. Started from DNGForge, its source folder is the one DNGForge is working in: the folder
of the last photo or folder opened, or, before that, the one DNGForge was launched from (the working
directory, e.g. a file manager's current folder). The raw files there are listed and selected at
startup; **Find raw files**, or Enter in the folder field, lists them again. A progress bar counts the
finished files (it does not move within a single conversion), and **Stop** stops after the
file in progress. The converter uses the same interface language as DNGForge.
DNG output goes into a subfolder, to be opened separately with **Open Folder…**.

Output options:
- **JPG** — extracts the embedded preview (via `exiftool`) and optionally resizes/recompresses it
  with Pillow; at original resolution, extraction can be lossless (no recompression at all)
- **DNG lossy** / **DNG lossless** — via Adobe DNG Converter

Resolution is a cap, never an upscale: original, a target megapixel count, 4K (3840px long edge),
or 2048px. JPEG quality is editable (default 69). Optionally sets each output file's
modification date from its EXIF shooting date, so converted files keep sorting correctly in a
file browser. Detects Adobe DNG Converter and `exiftool` automatically and shows which required
tools are missing. Preferences (format/resolution/quality) persist between runs in
`dng_converter_gui.cfg.json` (not tracked in the repo).

Run with:

```
pythonw dng_converter_gui.pyw
```

## Structure

- `DNGForge.pyw` — main application (a single `DNGForge(QMainWindow)` class)
- `dng_converter_gui.pyw` — standalone batch NEF/DNG → JPG/DNG converter, see above
- `backups/` — significant earlier versions, kept for reference
- `reference/` — third-party code consulted as reference (not included in the repo)

## License

[MIT](LICENSE)
