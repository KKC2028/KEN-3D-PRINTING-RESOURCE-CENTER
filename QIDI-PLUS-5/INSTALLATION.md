# Installation

Experimental community presets for QIDI PLUS 5 (X-Plus 5) only, with the exact nozzle diameter. Do not install as MAX 4 presets. Check printer, nozzle, spool, plate, temperatures, chamber, cooling, flow and process settings before printing. Calibrate on your exact hardware. Physical print validation is pending.

## Individual downloads
Extract this archive. Use only profiles matching your printer and nozzle. In QIDI Studio 02.07.02.73, select X-Plus 5 with matching nozzle, back up your existing user presets, and import one matching JSON using File > Import > Import Configs. INFO files accompany the JSON for native folder installation; do not import INFO as JSON. Never edit factory folders. If rejected, stop. Filament profiles appear under Filaments > User presets > Custom; process profiles appear in the process user preset dropdown. Start with a small test, inspect every setting and preview a sliced cube before printing. Factory parents, including unspecified settings, must match. TPU direct feed. Only textured plate temperatures are overridden; other plate/chamber values inherit factory settings. Calibrate flow, pressure advance and retraction.

## Installer
Use the v1.0.1 Windows installer for the tested file installation route. Requires Python 3.10+ with Tkinter, matching factory definitions, and local PLUS 5 marker presets. Follow the README in its ZIP to create the marker presets, close QIDI Studio, preview selection, install, and inspect reports. Existing files are never overwritten; backups and transaction rollback are provided. Start with one brand / nozzle. Do not use a different printer or change system definitions to bypass compatibility checks.
