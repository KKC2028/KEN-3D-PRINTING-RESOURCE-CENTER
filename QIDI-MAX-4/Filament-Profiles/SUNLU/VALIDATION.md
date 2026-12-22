# Validation record — v1.0.0 (2026-12-22)

- 34 existing native-format pairs extracted unchanged from KEN_QIDI_MAX4_Profile_Installer_v1.0.zip, embedded KEN_QIDI_MAX4_Filament_and_Process_Library_v1.0.zip.
- SHA-256 rechecked against original manifest for every JSON and INFO.
- JSON parsed; filenames, preset names/IDs, version and extruder metadata compared to KEN TEST FILAMENT.json; INFO structure and non-parent values compared to KEN TEST FILAMENT.info.
- Nozzle-specific parent names and base IDs agree with the original library manifest. That library records prior native system archive validation; original factory base files were not directly available for a fresh inheritance resolution in this publication.
- 60 inventory entries: 34 experimental candidates, 26 held (not included as importable files), including grouped PLA/ABS formulations, PA12 and some unsupported nozzle combinations.
- Original standalone guide has 55 syntactically parsed JSON blocks; retained as historical reference only. The broader library inventory includes five additional entries from other source material.
- No live QIDI Studio import, slicing, physical print, or manufacturer approval has been established. This is a static package/format check only.
- No factory firmware, executable installer, G-code or original private test export included.
