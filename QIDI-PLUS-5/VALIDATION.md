# Validation status — 22 December 2026

- 402 filament + 12 optional process presets; 162 filament combinations withheld. All 414 native JSON/INFO pairs were checked offline against the submitted X 5 Series factory definitions (02.07.02.73).
- Two 0.4 mm pilots were imported, selected and their settings inspected in QIDI Studio.
- Windows installer v1.0.1: 116 new pairs installed, followed by 296 more; two existing pilot pairs were preserved. 824 new files were verified and 414 profiles were installed or already present. 0.4 mm filament visibility in Custom confirmed by Ken.
- Pending: all other nozzle visibility, bulk process visibility, live rollback, representative slicing and physical print validation. No claim of material/manufacturer certification.
- Installer v1.0.2 adds mandatory acknowledgment and optional targeted QIDI Studio closing. Its automated tests passed (24); its new Windows UI/task-close behavior has not yet been tested on Windows. Version 1.0.3 adds strict active-folder detection, backup exclusion, and normal-close cancellation. 33 automated tests passed including full install/rollback and factory checks. New Windows controls, other nozzle visibility and physical prints remain to be independently verified.
- No factory originals, machine configurations, firmware, or G-code are distributed. The existing nested staging documentation records the earlier private-test stage; this validation note records the later Windows installation test.
