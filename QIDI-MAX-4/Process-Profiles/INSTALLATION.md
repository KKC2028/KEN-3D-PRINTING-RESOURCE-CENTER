# Installing one process preset (Windows)

Target: QIDI MAX 4 (X-Max 4), QIDI Studio native user preset version 2.7.2.73, Direct Drive Standard. PLUS 5 and other versions are not verified.

1. Download the archive or the two matching JSON/INFO files from your nozzle folder. Extract the ZIP, if applicable.
2. In QIDI Studio, select X-Max 4, your nozzle and Standard flow. Save a custom process named KEN TEST PROCESS. The test locates your active process preset folder.
3. Locate that file using PowerShell:

   ```powershell
   Get-ChildItem $env:APPDATA,$env:LOCALAPPDATA -Recurse -Filter "KEN TEST PROCESS.json" -File -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
   ```

4. If several results appear, identify the active user folder. Close Studio and back up the folder outside the slicer config tree.
5. Copy only one matching JSON and INFO pair into the existing **process** folder. Do not put it into the filament or system preset directory. Never overwrite an existing file. For a 0.4 mm nozzle, an example is KEN 0.20mm Standard 3 Walls 30pct Gyroid.
6. Reopen Studio and confirm the profile appears with the correct printer, nozzle and extrusion variant. Inspect all effective settings and confirm native parent selection. Stop if a preset does not appear or values are unexpected.
7. Choose a compatible separately installed filament preset; verify nozzle, material, plate, temperature, flow, cooling and extrusion limits. Calibrate and inspect sliced preview before attempting a supervised small print. Do not disable safety protections.
8. Repeat only for other desired profiles. Cross-printer eSUN recipes are starting points, not calibrated profiles; omitted values come from the native parent.

## Rollback

Close Studio. Remove only the exact copied pair if unchanged. Restore the backup if necessary; do not replace newer edits or remove system presets.

## Integrity

PowerShell: `Get-FileHash -Algorithm SHA256 -LiteralPath "path-to-file"`. Compare to published SHA-256 values. These presets contain no scripts or machine G-code; Studio's own sync behavior depends on your configuration.
