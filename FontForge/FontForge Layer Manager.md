# FontForge Layer Manager (`layer_manager.py`)

A lightweight, GUI-driven Python plugin for **FontForge** that simplifies batch layer management across a single active glyph, a custom selection of glyphs, or an entire font project.

## Features

* **Add Custom Layers:** Create new **Background (Guide)** or **Foreground (Printable)** layers and initialize them across your chosen glyph scope.
* **Safe Layer Deletion:** Clear all contours, points, and references from a custom layer without triggering C-level memory crashes (`Segmentation Fault`) in FontForge.
* **Rename & Migrate Layers:** Rename custom layers in place across the entire font, or migrate layer contents to a new layer name for specific glyphs.
* **Flexible Target Scopes:** Apply any operation to:
  * **Current Active Glyph** (when editing in the Glyph View)
  * **Selected Glyphs** (highlighted in the Font View)
  * **All Glyphs in Font**
* **System Layer Protection:** Automatically hides and protects built-in FontForge layers (`Fore`, `Back`, `Guide`) from accidental deletion or renaming.

## Workflow & UI Preview

```text
FontForge Menu: [ Tools ] ──▶ [ Layer Manager... ]
                                      │
                                      ▼
                     ┌─────────────────────────────────┐
                     │          Layer Manager          │
                     │       Select an operation:      │
                     │                                 │
                     │  [ Add Layer ]                  │
                     │  [ Delete Layer ]               │
                     │  [ Rename Layer ]               │
                     │  [ Cancel ]                     │
                     └────────────────┬────────────────┘
                                      │
                                      ▼
                     ┌─────────────────────────────────┐
                     │          Target Scope           │
                     │  Apply this action to which...? │
                     │                                 │
                     │  [ Current Active Glyph ]       │
                     │  [ Selected Glyphs ]            │
                     │  [ All Glyphs in Font ]         │
                     │  [ Cancel ]                     │
                     └────────────────┬────────────────┘
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        ▼                             ▼                             ▼
┌───────────────┐             ┌───────────────┐             ┌───────────────┐
│   Add Layer   │             │ Delete Layer  │             │ Rename Layer  │
├───────────────┤             ├───────────────┤             ├───────────────┤
│ 1. Enter Name │             │ 1. Pick Layer │             │ 1. Pick Layer │
│ 2. Pick Type: │             │ 2. Clear Data │             │ 2. Enter New  │
│   • Background│             │    on Target  │             │    Name       │
│   • Foreground│             │    Glyphs     │             │ 3. Rename /   │
│ 3. Initialize │             │               │             │    Migrate    │
└───────────────┘             └───────────────┘             └───────────────┘
```

## Installation

### Option 1: Install as a Permanent Menu Plugin (Recommended)
1. Locate your FontForge user `python` directory:
   * **Linux / macOS:** `~/.config/fontforge/python/`
   * **Windows:** `C:\Users\<YourUsername>\AppData\Roaming\FontForge\python\`
   *(Tip: You can verify your exact directory by running `import fontforge, os; fontforge.postNotice("Path", os.path.join(fontforge.getPrefs("PrefsDir") or "", "python"))` inside FontForge's script dialog.)*
2. Copy `layer_manager.py` into that `python` folder (create the folder if it does not exist).
3. Restart FontForge. The tool will appear under **Tools → Layer Manager...** in both the Font View and Glyph View.

### Option 2: Run On-Demand (No Installation)
1. Open your font in FontForge.
2. Go to **File → Execute Script...**
3. Paste the contents of `layer_manager.py` (or load the file) and click **OK**.

## Usage

1. Open your `.sfd` project in FontForge.
2. Launch **Tools → Layer Manager...**
3. Choose an **Operation**:
   * **Add Layer:** Enter a layer name and select whether it should act as a *Background (Guide)* or *Foreground (Printable)* layer.
   * **Delete Layer:** Select an existing custom layer to clear its contents.
   * **Rename Layer:** Select an existing custom layer and provide its new name.
4. Choose a **Target Scope**:
   * *Current Active Glyph*, *Selected Glyphs*, or *All Glyphs in Font*.

## Technical Notes & Limitations

* **Removing Empty Layer Names from Master List:** To prevent stability issues in FontForge's C core, deleting a layer clears all outline data on the targeted glyphs rather than forcibly removing the key from `font.layers` via Python. If you wish to remove an unused layer name from the font's master layer table completely, navigate to **Element → Font Info → Layers** after clearing it.
* **File Format:** Always save your working files in FontForge's native **`.sfd`** format to preserve custom layers, as compiled formats like `.otf` and `.ttf` flatten or discard non-standard guide layers upon export.

## License

Copyright (c) 2026 Stefan Peev. Released under the **MIT License**.
