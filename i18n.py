"""Interface language of DNGForge and of the batch converter.

The English text is the key: tr() returns it unchanged in English and looks it up in the table of
the chosen language otherwise. The choice is saved per user; until then it follows Windows.
"""
import ctypes
import json
import os
from pathlib import Path

LANGUAGES = {"en": "English", "it": "Italiano"}
_SETTINGS = Path(os.environ.get("APPDATA") or Path.home()) / "DNGForge" / "language.json"


def _windows_language():
    try:
        primary = ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF
    except (AttributeError, OSError):
        return "en"
    return "it" if primary == 0x10 else "en"  # 0x10 = Italian


def _load():
    try:
        code = json.loads(_SETTINGS.read_text(encoding="utf-8"))["language"]
        if code in LANGUAGES:
            return code
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return _windows_language()


_current = _load()


def language():
    return _current


def set_language(code):
    """Saves the choice; it applies from the next start."""
    _SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    _SETTINGS.write_text(json.dumps({"language": code}), encoding="utf-8")


def tr(text):
    return IT.get(text, text) if _current == "it" else text


IT = {
    # menus and buttons
    "File": "File", "Edit": "Modifica", "View": "Visualizza", "Language": "Lingua",
    "The new language applies from the next start of DNGForge.": "La nuova lingua vale dal prossimo avvio di DNGForge.",
    "Open DNG…": "Apri DNG…", "Open Folder…": "Apri cartella…", "Save DNG": "Salva DNG",
    "Save All": "Salva tutto", "Save All Modified": "Salva tutte le modificate",
    "Delete Photo…": "Elimina foto…", "Revert to Last Save": "Ripristina l'ultimo salvataggio",
    "Export Preview as JPEG…": "Esporta anteprima come JPEG…",
    "Batch RAW Converter…": "Convertitore RAW in serie…", "Batch RAW Converter": "Convertitore RAW in serie",
    "Close Photo": "Chiudi foto", "Exit": "Esci", "Undo": "Annulla", "Redo": "Ripeti",
    "Copy Settings": "Copia impostazioni", "Paste Settings": "Incolla impostazioni",
    "Zoom In": "Ingrandisci", "Zoom Out": "Riduci", "Zoom to Fit": "Adatta alla finestra", "Zoom 100%": "Zoom 100%",
    "Rotate 90° Left": "Ruota di 90° a sinistra", "Rotate 90° Right": "Ruota di 90° a destra",
    "Rotate 180°": "Ruota di 180°", "Rotate 90° left (Ctrl+[)": "Ruota di 90° a sinistra (Ctrl+[)",
    "Rotate 90° right (Ctrl+])": "Ruota di 90° a destra (Ctrl+])",
    "🔍 Select Area": "🔍 Seleziona area", "👁 Default": "👁 Predefinito",
    "ⓘ XMP": "ⓘ XMP", "ⓘ EXIF": "ⓘ EXIF", "ⓘ Metadata": "ⓘ Metadati",
    "Shows the preview with every control at its default value (crop/straighten excluded, kept as-is) — on/off":
        "Mostra l'anteprima con tutti i comandi al valore predefinito (ritaglio e raddrizzamento restano) — sì/no",
    "Shows the -XMP-crs:* tags (the editing 'recipe') saved in the file":
        "Mostra i tag -XMP-crs:* (la «ricetta» delle modifiche) salvati nel file",
    "Shows the EXIF tags (camera capture/calibration data: ColorMatrix, AsShotNeutral, Make/Model/Lens, ...) saved in the file":
        "Mostra i tag EXIF salvati nel file (dati di scatto e calibrazione: ColorMatrix, AsShotNeutral, marca, modello, obiettivo, ...)",
    "Shows the read-only metadata fields (dimensions, exposure, ISO, camera/lens, ...) — formerly the sidebar's own 'Metadata' panel":
        "Mostra i metadati in sola lettura (dimensioni, esposizione, ISO, fotocamera e obiettivo, ...)",
    "Opens the batch NEF/DNG converter in its own window, starting in the current folder":
        "Apre il convertitore NEF/DNG in serie in una finestra propria, nella cartella corrente",
    "Writes the edits and the new preview into the DNG (Ctrl+S)": "Scrive nel DNG le modifiche e la nuova anteprima (Ctrl+S)",
    "Saves every modified photo, the ones with a red dot (Ctrl+Shift+S)":
        "Salva tutte le foto modificate, quelle con il pallino rosso (Ctrl+Shift+S)",
    "Click to adjust with the arrow keys": "Fare clic per regolare con i tasti freccia",
    "Open a DNG file (File → Open DNG…)": "Aprire un file DNG (File → Apri DNG…)",

    # control panel
    "Basic": "Di base", "Profile": "Profilo", "Crop & Straighten": "Ritaglio e raddrizzamento", "Crop": "Ritaglia",
    "Reset": "Ripristina", "Straighten (draw line)": "Raddrizza (traccia linea)",
    "Drag on the image along something that should be horizontal or vertical (Esc cancels)":
        "Trascinare sull'immagine lungo qualcosa che deve essere orizzontale o verticale (Esc annulla)",
    "Rotation": "Rotazione", "White Balance": "Bilanciamento del bianco", "Temperature": "Temperatura",
    "Tint": "Tinta", "Pick White Balance": "Campiona il bianco", "Basic Corrections": "Correzioni di base",
    "Exposure": "Esposizione", "Contrast": "Contrasto", "Tone": "Tono", "Highlights": "Luci", "Shadows": "Ombre",
    "Whites": "Bianchi", "Blacks": "Neri", "Presence": "Presenza", "Texture": "Texture", "Clarity": "Chiarezza",
    "Dehaze": "Rimuovi foschia", "Vibrance": "Vividezza", "Saturation": "Saturazione", "Tone Curve": "Curva di viraggio",
    "Point Curve": "Curva a punti", "Reset Curve": "Ripristina curva", "Parametric": "Parametrica",
    "Lights": "Chiari", "Darks": "Scuri", "Shadow Split": "Divisione ombre", "Midtone Split": "Divisione mezzitoni",
    "Highlight Split": "Divisione luci", "HSL / Color": "HSL / Colore", "Hue": "Tonalità", "Luminance": "Luminanza",
    "Red": "Rosso", "Orange": "Arancione", "Yellow": "Giallo", "Green": "Verde", "Aqua": "Acqua", "Blue": "Blu",
    "Purple": "Viola", "Magenta": "Magenta", "Convert to Black & White": "Converti in bianco e nero",
    "Gray Mixer": "Miscela B/N", "Split Toning": "Viraggio parziale", "Shadow Hue": "Tonalità ombre",
    "Shadow Saturation": "Saturazione ombre", "Highlight Hue": "Tonalità luci", "Highlight Saturation": "Saturazione luci",
    "Balance": "Bilanciamento", "Detail": "Dettaglio", "Sharpening": "Nitidezza", "Amount": "Fattore",
    "Radius": "Raggio", "Masking": "Mascheratura", "Noise Reduction": "Riduzione disturbo",
    "Luminance Detail": "Dettaglio luminanza", "Luminance Contrast": "Contrasto luminanza", "Color": "Colore",
    "Color Detail": "Dettaglio colore", "Color Smoothness": "Uniformità colore", "Defringe": "Rimuovi frange",
    "Purple Amount": "Fattore viola", "Purple Hue Lo": "Tonalità viola min", "Purple Hue Hi": "Tonalità viola max",
    "Green Amount": "Fattore verde", "Green Hue Lo": "Tonalità verde min", "Green Hue Hi": "Tonalità verde max",
    "Lens Corrections": "Correzioni obiettivo", "Enable Profile Corrections": "Attiva correzioni del profilo",
    "Remove Chromatic Aberration": "Rimuovi aberrazione cromatica", "Effects": "Effetti",
    "Post-Crop Vignette": "Vignettatura dopo il ritaglio", "Midpoint": "Punto centrale", "Feather": "Sfumatura",
    "Roundness": "Rotondità", "Style": "Stile", "Grain": "Grana", "Size": "Dimensione", "Frequency": "Frequenza",
    "Radial Filter": "Filtro radiale", "Place Radial Filter": "Inserisci filtro radiale", "Remove": "Rimuovi",
    "Show handles / edit": "Mostra maniglie / modifica", "Size X": "Dimensione X", "Size Y": "Dimensione Y",
    "Invert": "Inverti", "Graduated Filter": "Filtro graduato", "Place Graduated Filter": "Inserisci filtro graduato",
    "Spot Removal": "Rimozione macchie", "Place Spot": "Inserisci punto", "Opacity": "Opacità",

    # choices in the lists (the English name stays in the file)
    "Custom": "Personalizzato", "As Shot": "Come scattato", "Auto": "Automatico", "Daylight": "Luce diurna",
    "Cloudy": "Nuvoloso", "Shade": "Ombra", "Tungsten": "Tungsteno", "Fluorescent": "Fluorescente",
    "Flash": "Flash", "Camera Matching…": "Come la fotocamera…", "Default": "Predefinito",
    "Eye Perception": "Percezione visiva", "Linear": "Lineare", "Medium Contrast": "Contrasto medio",
    "Strong Contrast": "Contrasto forte", "Original": "Originale", "Freeform": "Libero",
    "Highlight Priority": "Priorità luci", "Color Priority": "Priorità colore",
    "Paint Overlay": "Sovrapposizione colore", "Heal": "Correggi", "Clone": "Clona", "Fit": "Adatta",

    # metadata
    "Metadata": "Metadati", "File Name": "Nome file", "Dimensions": "Dimensioni", "Cropped": "Ritagliata",
    "Date Taken": "Data di scatto", "Exposure Time": "Tempo di posa", "Aperture": "Diaframma",
    "Focal Length": "Lunghezza focale", "Focal Length (35mm)": "Lunghezza focale (35 mm)",
    "Brightness Value": "Valore di luminosità", "Exposure Bias": "Compensazione esposizione", "ISO": "ISO",
    "Exposure Program": "Programma di esposizione", "Metering Mode": "Misurazione", "Make": "Marca",
    "Model": "Modello", "Lens": "Obiettivo", "Software": "Software",

    # messages
    "lensfunpy not installed — no lens correction available": "lensfunpy non installato — correzione obiettivo non disponibile",
    "camera not identified in the EXIF metadata": "fotocamera non identificata nei metadati EXIF",
    "lens not identified in the EXIF metadata (no Composite:LensID)":
        "obiettivo non identificato nei metadati EXIF (manca Composite:LensID)",
    "focal length or aperture missing from the EXIF metadata": "lunghezza focale o diaframma mancanti nei metadati EXIF",
    "recognised: {0} + {1}": "riconosciuto: {0} + {1}", "Histogram not available": "Istogramma non disponibile",
    "Adobe DNG Converter Not Found": "Adobe DNG Converter non trovato",
    "DNGForge requires Adobe DNG Converter: it's the only rendering engine this app uses, there's no internal fallback algorithm anymore.\n\nPaths checked:\nC:\\Program Files\\Adobe\\Adobe DNG Converter\\Adobe DNG Converter.exe\nC:\\Program Files (x86)\\Adobe\\Adobe DNG Converter\\Adobe DNG Converter.exe\n\nInstall it (free, from Adobe) and restart DNGForge.":
        "DNGForge richiede Adobe DNG Converter, l'unico motore di resa del programma.\n\nPercorsi controllati:\nC:\\Program Files\\Adobe\\Adobe DNG Converter\\Adobe DNG Converter.exe\nC:\\Program Files (x86)\\Adobe\\Adobe DNG Converter\\Adobe DNG Converter.exe\n\nInstallarlo (è gratuito, di Adobe) e riavviare DNGForge.",
    "Ready": "Pronto", "Click a neutral (gray/white) area of the image…": "Fare clic su una zona neutra (grigia o bianca)…",
    "White balance set from click: {0:.0f}K, tint {1:.0f}": "Bilanciamento del bianco dal punto scelto: {0:.0f}K, tinta {1:.0f}",
    "Click the image to place a new radial filter…": "Fare clic sull'immagine per inserire un filtro radiale…",
    "Radial filter {0} of {1} selected": "Filtro radiale {0} di {1} selezionato",
    "Click the image to place a new graduated filter…": "Fare clic sull'immagine per inserire un filtro graduato…",
    "Graduated filter {0} of {1} selected": "Filtro graduato {0} di {1} selezionato",
    "Click the spot to remove…": "Fare clic sulla macchia da rimuovere…", "Spot {0} of {1} selected": "Punto {0} di {1} selezionato",
    "Drag along a line that should be horizontal or vertical": "Trascinare lungo una linea che deve essere orizzontale o verticale",
    "Open DNG": "Apri DNG", "DNG files (*.dng)": "File DNG (*.dng)", "File not found:\n{0}": "File non trovato:\n{0}",
    "Batch RAW Converter started in {0}": "Convertitore RAW avviato in {0}", "Open Folder": "Apri cartella",
    "Failed to Open Folder": "Impossibile aprire la cartella", "No .dng files found in {0}": "Nessun file .dng in {0}",
    "{0} .dng file(s) found in {1} — loading previews…": "{0} file .dng in {1} — caricamento delle anteprime…",
    "Previews loaded": "Anteprime caricate", "Not a DNG File": "Non è un file DNG",
    "{0} cannot be opened: only DNG files are supported.\n\nCamera raw files can be converted to DNG with Batch RAW Converter.":
        "Impossibile aprire {0}: sono gestiti solo file DNG.\n\nI file raw della fotocamera si convertono in DNG con il Convertitore RAW in serie.",
    "Opening {0}…": "Apertura di {0}…", "DNGForge — {0}": "DNGForge — {0}",
    "real DNG colorimetry": "colorimetria del DNG",
    "approximate colorimetry (ColorMatrix not available)": "colorimetria approssimata (ColorMatrix non disponibile)",
    "editing": "modifiche", "{0} radial filter(s)": "filtri radiali: {0}", "{0} graduated filter(s)": "filtri graduati: {0}",
    "{0} spot(s) removed": "macchie rimosse: {0}", "crop": "ritaglio", " and ": " e ",
    " — {0} restored": " — ripristinati: {0}", " — unsaved changes restored": " — modifiche non salvate ripristinate",
    "{0} — {1}x{2} (loaded in {3:.2f}s, {4}){5}": "{0} — {1}x{2} (caricata in {3:.2f}s, {4}){5}",
    "XMP-crs Tags (editing)": "Tag XMP-crs (modifiche)", "EXIF Tags (camera)": "Tag EXIF (fotocamera)",
    "(no -XMP-crs:* tags found in this file — likely a file never edited by Lightroom/Camera Raw/DNGForge, see CLAUDE.md 'Virgin-file defaults')":
        "(nessun tag -XMP-crs:* nel file: probabilmente mai modificato con Lightroom, Camera Raw o DNGForge)",
    "(no EXIF tags found in this file)": "(nessun tag EXIF nel file)",
    "exiftool not found: unable to read the tags.": "exiftool non trovato: impossibile leggere i tag.",
    "exiftool read failed: {0}": "Lettura con exiftool non riuscita: {0}", "Copy to Clipboard": "Copia negli appunti",
    "Close": "Chiudi", "Preview from cache": "Anteprima dalla cache",
    "Rendering Adobe DNG Converter preview…": "Resa dell'anteprima con Adobe DNG Converter…",
    "Adobe DNG Converter preview updated": "Anteprima aggiornata",
    "Adobe DNG Converter render failed — preview unchanged": "Resa non riuscita — anteprima invariata",
    "Default preview off": "Anteprima predefinita disattivata", "Rendering default preview…": "Resa dell'anteprima predefinita…",
    "Default preview ready": "Anteprima predefinita pronta", "Default preview render failed": "Resa dell'anteprima predefinita non riuscita",
    "Rendering zoom detail…": "Resa del dettaglio ingrandito…", "Zoom detail: {0}×{1}px{2}": "Dettaglio ingrandito: {0}×{1}px{2}",
    "Zoom detail render failed": "Resa del dettaglio non riuscita",
    " — at this level zoom is purely digital (no extra native detail)": " — a questo livello lo zoom è solo digitale",
    "Nothing to undo": "Niente da annullare", "Undone ({0} step(s) still available)": "Annullato (passi ancora disponibili: {0})",
    "Nothing to redo": "Niente da ripetere", "Redone ({0} step(s) still available)": "Ripetuto (passi ancora disponibili: {0})",
    "Settings copied": "Impostazioni copiate", "Settings pasted": "Impostazioni incollate",
    "Discard all unsaved changes and reload the file from its last save?":
        "Scartare le modifiche non salvate e ricaricare il file dall'ultimo salvataggio?",
    "Unsaved Changes": "Modifiche non salvate", "'{0}' has unsaved changes.\n\nSave before closing?":
        "'{0}' ha modifiche non salvate.\n\nSalvare prima di chiudere?",
    "Photo closed": "Foto chiusa", "No modified photos to save": "Nessuna foto modificata da salvare",
    "Save {0} modified photo(s)? The changes are written into the DNG files.":
        "Salvare le foto modificate ({0})? Le modifiche vengono scritte nei file DNG.",
    "Cancel": "Annulla", "Saving {0} ({1} of {2})…": "Salvataggio di {0} ({1} di {2})…",
    "Saved {0} of {1} photo(s)": "Foto salvate: {0} di {1}", " — not saved: ": " — non salvate: ",
    "Saved to {0}": "Salvato in {0}", "Delete Photo": "Elimina foto", "Move '{0}' to the Recycle Bin?": "Spostare '{0}' nel Cestino?",
    "Delete Failed": "Eliminazione non riuscita",
    "The 'send2trash' library isn't installed (pip install send2trash).": "La libreria 'send2trash' non è installata (pip install send2trash).",
    "'{0}' moved to the Recycle Bin": "'{0}' spostata nel Cestino", "Save Failed": "Salvataggio non riuscito",
    "exiftool not found: unable to write the changes into the DNG.": "exiftool non trovato: impossibile scrivere le modifiche nel DNG.",
    "Updating DNG preview and metadata…": "Aggiornamento di anteprima e metadati del DNG…",
    "Adobe DNG Converter failed to render the local adjustments at full resolution":
        "Adobe DNG Converter non è riuscito a rendere le regolazioni locali a piena risoluzione",
    "Adobe DNG Converter failed to render the file at full resolution":
        "Adobe DNG Converter non è riuscito a rendere il file a piena risoluzione",
    "Unable to extract the rendered preview from Adobe DNG Converter": "Impossibile estrarre l'anteprima prodotta da Adobe DNG Converter",
    "Saved to {0} ({1:.1f}s) — rendered by Adobe DNG Converter, consistent with Lightroom/ACR for the same tags":
        "Salvato in {0} ({1:.1f}s) — resa di Adobe DNG Converter, coerente con Lightroom/ACR",
    "Save failed": "Salvataggio non riuscito", "Export Failed": "Esportazione non riuscita",
    "exiftool not found: unable to render the preview.": "exiftool non trovato: impossibile rendere l'anteprima.",
    "Export Preview as JPEG": "Esporta anteprima come JPEG", "JPEG files (*.jpg *.jpeg)": "File JPEG (*.jpg *.jpeg)",
    "Rendering full resolution with Adobe DNG Converter for export…": "Resa a piena risoluzione per l'esportazione…",
    " (metadata/timestamp not set: exiftool error)": " (metadati e data non impostati: errore di exiftool)",
    "Preview exported to {0} ({1:.1f}s){2}": "Anteprima esportata in {0} ({1:.1f}s){2}", "Export failed": "Esportazione non riuscita",
    "Session cache not updated: {0}": "Cache della sessione non aggiornata: {0}",
    "Session Cache Not Saved": "Cache della sessione non salvata", "Exit DNGForge": "Esci da DNGForge",
    "Exit DNGForge?": "Uscire da DNGForge?", "Keep the cache for the next session?": "Conservare la cache per la prossima sessione?",
    "Cached previews: {0}.": "Anteprime in cache: {0}.",
    "\nPhotos with changes not saved into the DNG: {0}.": "\nFoto con modifiche non salvate nel DNG: {0}.",
    "Yes": "Sì", "No": "No",
    "Keep": "Conserva", "Clear": "Svuota", "Clear Cache": "Svuota la cache",
    "The unsaved changes of {0} photo(s) will be lost.\n\nClear anyway?":
        "Le modifiche non salvate di {0} foto andranno perse.\n\nSvuotare comunque?",

    # batch converter
    "Batch RAW conversion (DNG/NEF)": "Elaborazione raw (DNG/NEF) — serie",
    "Source folder (with the .dng/.nef files)": "Cartella sorgente (contenente i .dng/.nef)",
    "Browse…": "Sfoglia…", "Current folder": "Cartella corrente", "Output format": "Formato output",
    "Resolution (long-side limit; never enlarges)": "Risoluzione (limite lato lungo; non ingrandisce)",
    "Original size": "Originale", "4K (long side 3840)": "4K (lato lungo 3840)", "2048 (long side)": "2048 (lato lungo)",
    "Quality (q):": "Qualità (q):",
    "At original resolution: extract without recompressing (lossless)":
        "A risoluzione originale: estrai senza ricomprimere (lossless)",
    "keep the full-resolution JPEGs (fullsize/)": "conserva i JPEG a piena risoluzione (fullsize/)",
    "Output and options": "Output e opzioni", "Output subfolder:": "Sottocartella output:",
    "in the current folder (JPG only)": "nella cartella corrente (solo JPG)",
    "Set the file date from Exif": "Imposta data del file da Exif",
    "Include subfolders (recursive)": "Includi sottocartelle (ricorsivo)",
    ".dng/.nef raw files found  (Ctrl+A = all)": "File raw .dng/.nef trovati  (Ctrl+A = tutti)",
    "🔍 Find raw files": "🔍 Cerca raw", "Command preview (first selected file)": "Anteprima comandi (primo file selezionato)",
    "▶  Start": "▶  Avvia", "⏹  Stop": "⏹  Interrompi", "Required tools: ": "Tool necessari: ",
    "   →  the ones marked ✗ are needed (Pillow: pip install Pillow)":
        "   →  procurarsi quelli con ✗ (Pillow: pip install Pillow)",
    "(preview error: {0})": "(errore anteprima: {0})", "Warning": "Attenzione",
    "Select a valid folder first.": "Selezionare prima una cartella valida.", "Select a valid folder.": "Selezionare una cartella valida.",
    "No file selected.": "Nessun file selezionato.", "Give an output subfolder.": "Indicare una sottocartella di output.",
    "Missing tools": "Tool mancanti", "Missing:\n\n": "Mancano:\n\n", "{0} raw files found": "{0} file raw trovati",
    "Starting: {0} files · format {1} · resolution {2}\n": "Inizio: {0} file · formato {1} · risoluzione {2}\n",
    "Running… 0 of {0}": "In corso… 0 di {0}", "Stopping…": "Interruzione…", "Running…": "In corso…",
    "Completed": "Completato", "Stopped": "Interrotto", "{0}: {1} of {2}": "{0}: {1} di {2}", "{0} {1} of {2}": "{0} {1} di {2}",
    "    (no Exif date found: file date unchanged)": "    (data Exif non trovata: data file invariata)",
    "    (cannot set the date: {0})": "    (impossibile impostare la data: {0})",
    "set file date from Exif → {0}/{1}.dng": "imposta data file da Exif → {0}/{1}.dng",
    "set file date from Exif → {0}/{1}.jpg": "imposta data file da Exif → {0}/{1}.jpg",
    "resize to long side {0} px, ": "ridimensiona a lato lungo {0} px, ", "resize to {0} MP, ": "ridimensiona a {0} MP, ",
    "(delete temporary file {0}.jpg)": "(elimina file temporaneo {0}.jpg)",
    "    ✗ Extraction failed: {0}": "    ✗ Estrazione fallita: {0}", "    ✗ No embedded JPEG in {0}": "    ✗ Nessun JPEG incorporato in {0}",
    "    ✗ Adobe DNG Converter produced no output": "    ✗ Adobe DNG Converter non ha prodotto output",
    "  $ exiftool -b -JpgFromRaw \"{0}\"  (extraction)": "  $ exiftool -b -JpgFromRaw \"{0}\"  (estrazione)",
    "\nStopped by the user.": "\nInterrotto dall'utente.", "    ✗ Exception: {0}": "    ✗ Eccezione: {0}",
    "\n{0}\nCompleted: {1} OK, {2} errors\n{0}": "\n{0}\nCompletato: {1} OK, {2} errori\n{0}",
}
