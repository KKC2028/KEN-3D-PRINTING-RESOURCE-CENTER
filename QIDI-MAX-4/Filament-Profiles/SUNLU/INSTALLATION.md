# Install one experimental SUNLU preset (Windows)
Target: QIDI MAX 4 (X-Max 4 in QIDI Studio), native user preset format 2.7.2.73, Direct Drive Standard only. Other versions and PLUS 5 are not verified.

1. Download the complete ZIP from the SUNLU page or the matching JSON and INFO pair. Extract the ZIP before use.
2. In QIDI Studio, select the X-Max 4, correct nozzle and Standard flow. Save a custom filament preset named KEN TEST FILAMENT. This locates the actual active local user preset folder.
3. In PowerShell, locate that file:

   ```powershell
   Get-ChildItem $env:APPDATA,$env:LOCALAPPDATA -Recurse -Filter "KEN TEST FILAMENT.json" -File -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
   ```

4. If several paths appear, identify the active local preset folder. Close QIDI Studio and back up the entire folder outside the slicer's config tree.
5. Copy just one matching JSON and INFO pair from the desired nozzle folder into that existing user filament directory. Start with a 0.4 mm PETG pair if you have that exact material and nozzle. Never overwrite existing files. Do not copy the containing folder, reference guides, or the ZIP into the preset folder.
6. Reopen Studio. Check the profile appears under the correct printer and nozzle; verify its inherited base preset and all effective settings against your exact spool, build plate, printer/nozzle specifications and firmware. Stop if the base preset is missing or settings look wrong.
7. Calibrate temperature, flow, pressure advance and retraction for your spool; preview the sliced job. Use appropriate ventilation and an approved nozzle/feed system. Abrasive and flexible materials must be compatible with the hardware. Do not disable safety protections.
8. Test a small print, with supervision, before adopting a preset. Repeat only for desired profiles, not all at once.

## Rollback
Close Studio and remove only the exact two newly copied files (if unchanged). Restore your backup if needed; do not overwrite newer user changes or factory profiles.

## Verification
The original package's manifest records parent IDs and SHA-256 hashes. This publication checks these against the extracted pairs and your actual test export structure. The INFO files are reconstructed local metadata from the prior library, not new Studio exports. Live import and physical print testing remain pending. Studio may sync if the user's configuration enables it; these files themselves contain no scripts, account identifiers or network settings.

To check a file hash in PowerShell: `Get-FileHash -Algorithm SHA256 -LiteralPath "path-to-file"`. Compare the value with Profile_Manifest.csv or SHA256SUMS.txt.
