# KEN QIDI X-Max 3 Library v1.0.0
Independent experimental filament collection for QIDI Studio 02.07.02.73. X-Max 3 only.
- 416 preset pairs: 62 (0.2 mm), 148 (0.4 mm), 117 (0.6 mm), 89 (0.8 mm).
- 26 commercial brands plus Generic. 571 additional entries unavailable: no source settings or downloads.
- Generic native inheritance only. Four native-name collisions use (Custom); no KEN prefix on installed names.
- No firmware, machine, process or G-code files are included.
- Native X 3 Series manifest and machine/filament archive used to validate printer, nozzle, material type, parent IDs and temperature ranges. Bed temperatures and max flow capped to native parent. Retraction, pressure advance and chamber inherit native settings. Original cross-printer reference JSON is not distributed.
- No live Windows, Studio import or physical test in this build. Backend simulation and catalog tests only.
## Installation
[Windows installer](downloads/KEN-QIDI-XMAX3-Filament-Installer-v1.0.0.zip). Extract and run START_INSTALLER.bat; Python 3.10+ with Tkinter required. Keep the existing XMAX3 GENERIC PLA TEST (actual Generic parent, base ID GFSL99). Close Studio; install the eSUN PLA+ Archive Starting Point pilot and verify under CUSTOM before installing the rest. Backups and rollback; never overwrite existing files.
## GitHub Pages
Upload this entire xmax3 folder into the existing docs folder. The entry point is docs/xmax3/index.html. No existing site file is included for replacement. Optionally add a link to xmax3/index.html to your existing docs/index.html. Do not change Pages configuration. Validate the pilot before promoting as a tested release.
