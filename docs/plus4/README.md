# KEN QIDI PLUS 4 Filament Library v1.1.1
Independent experimental catalog for QIDI Studio 02.07.02.73, X-Plus 4 only.

## Browse
Open [index.html](index.html). Choose a brand, model and nozzle. Search material names. Each candidate shows JSON, material settings, native parent and JSON/INFO downloads.
- 416 Generic-parent candidates: 0.2 mm: 62; 0.4 mm: 148; 0.6 mm: 117; 0.8 mm: 89.
- 571 reference-only entries; 987 total nozzle-specific catalog entries.
- Brand / material / nozzle folders contain original reference text and candidate pairs where eligible.
- [Generic inheritance audit](Generic_Inheritance_Audit.csv): 185 changed parents, 231 retained parents, 72 newly held (44 ASA, 17 PLA-CF, 8 PETG-CF, 1 PA12-CF, 1 PA6-CF, 1 PET-CF).
- Native Generic material parent required; no QIDI-branded fallback. Original reference settings are not installable presets.

## Installation
Download [KEN-QIDI-PLUS4-Filament-Installer-v1.1.1.zip](downloads/KEN-QIDI-PLUS4-Filament-Installer-v1.1.1.zip).
If previously installed v1.0.x, roll back using that old installer first. The new installer does not overwrite existing files.
In Studio choose X-Plus 4 / 0.4 Standard / actual Generic PLA. Save as **KEN PLUS4 GENERIC PLA TEST**.
Its JSON must inherit Generic PLA @Qidi X-Plus 4 0.4 nozzle and INFO must have base_id = QFSA90_30. A renamed QIDI PLA Basic preset is not accepted.
Close Studio, extract the installer and start START_INSTALLER.bat (Python 3.10+ and Tkinter required). Install the pilot, inspect it in Studio, close Studio again, and confirm before bulk installation. Backups and rollback are available.

## Validation
Native archive names, IDs, material type, nozzle compatibility and temperature ranges checked. Bed temperatures and flow capped against selected native parent. Chamber, pressure advance and retraction inherit native defaults. No printer configuration, process, G-code or firmware distributed. Backend tests simulate file installation on Linux; no live Windows GUI, slicer import, or physical print testing. Calibrate before printing.

## GitHub Pages integration
This package contains the complete plus4/ folder. Place that folder inside the existing repository docs/ folder so its entry point is docs/plus4/index.html. Keep all existing docs files and the Pages source configuration unchanged. To expose PLUS4 on your existing homepage, manually add a link to plus4/index.html in docs/index.html. This package does not include or replace the existing homepage. Do not publish as a tested release until pilot verified. Static files only; no external libraries.

Naming update v1.1.1: no KEN prefix on any installed filament. Ten native-name collisions receive (Custom) before @Qidi; all 416 material settings and parent IDs unchanged. Keep the existing Generic PLA test preset; no recreation needed. If earlier versions installed any presets, use that version’s rollback first to avoid duplicates; edited presets are preserved. Original reference data remains unchanged.
