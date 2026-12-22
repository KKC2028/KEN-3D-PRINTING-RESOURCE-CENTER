# MAX 4 installer source v1.0.3

Source is provided for review. To run, download and extract the complete installer ZIP from the [installer directory](../); the embedded profile payload is required.

# KEN QIDI MAX 4 Profile Installer v1.0.3 — experimental Windows test build

Independent community utility for Windows 10/11, Python 3.10+ including Tkinter. Target QIDI Studio native preset format 2.7.2.73 (application version 02.07.02.73 as recorded in the source library), X-Max 4 Direct Drive Standard. Do not use on PLUS 5, a different extruder variant, or an unmatched version. This is a source application, not a compiled EXE.

## New in v1.0.3

Fixed automatic destination discovery: previous versions could detect marker presets in MAX4 or PLUS5 transaction backups. Only actual QIDIStudio (or QIDI Studio / QIDI-Studio) application user profile folders under AppData are now enumerated and accepted. Backups, transaction folders, system folders and other nonstandard destinations are rejected even if selected manually. Existing normal user profile transactions remain compatible. If multiple actual user profiles have the valid markers, select the correct sibling pair manually. If your QIDI installation uses a different layout, stop and report the path; do not bypass the check. No profile data changed.

## New in v1.0.2

- Mandatory MAX 4-specific notice at startup with **I understand** and Cancel; a reminder after installation, and a Profile notice button.
- **Close QIDI Studio / Task killer** checks running processes, offers a normal close of recognized QIDI Studio desktop processes in the current Windows session, and rechecks that Studio is closed. Save your projects and ensure no active print depends on Studio before closing it. If normal close is accepted but Studio remains running, a separate confirmation offers force close. Force close may discard unsaved work. Declining normal close cancels the operation. No other programs, process trees, or wildcard targets are terminated. Other sessions or unknown executable names must be closed manually.
- Installation and rollback recheck Studio immediately before file changes. Keep Studio closed throughout the operation.
- Persistent diagnostic log: %LOCALAPPDATA%\KEN QIDI MAX4 Profile Installer\Diagnostics.log. Added All nozzles and complete per-profile preview logging, and verify newly written files against the original payload hashes.
- Optional visible console mode: `py -3 ken_console.py --nozzle 0.4` previews only. To install the two pilots, run `py -3 ken_console.py --pilot --install --close-studio`. For bulk installation after verifying the pilots, run `py -3 ken_console.py --nozzle all --install --close-studio` (optionally add `--type filament` or `--type process`). The console requires typed acknowledgment and explicit installation confirmation. If the close flag is omitted, Studio must be closed manually.
- No profile data or transaction format changes. Existing v1.0.1 transactions remain usable when the original target folders and marker presets still exist. Do not run MAX 4 and PLUS 5 installers concurrently.

## What it does

- Installs selected pairs from the bundled 519 experimental presets (488 filament, 31 process); four nozzle sizes.
- Checks the embedded library SHA-256, individual preset hashes and identities.
- Previews new, identical and conflicting pairs; skips existing files.
- Backs up existing flat user preset files, records transaction hashes, and supports removal of unchanged files added by that transaction.
- No administrator permission, internet access, package downloads, firmware changes, printer control or third-party Python dependencies are required by this app. QIDI Studio's own sync behavior depends on its settings.

## Before using

1. Download the installer ZIP. Verify the SHA-256 using PowerShell: `Get-FileHash -Algorithm SHA256 -LiteralPath "path-to-downloaded-zip"`. Compare with the GitHub checksum. Extract the entire ZIP into a local folder such as C:\KENQIDIInstaller. Do not run from inside the archive.
2. Ensure Python 3.10+ with Tkinter is already installed. The launcher does not download Python.
3. In your existing QIDI Studio, choose X-Max 4, 0.4 mm, Direct Drive Standard. Select the exact **Generic PLA @Qidi X-Max 4 0.4 nozzle** filament parent and save a new user filament preset named **KEN TEST FILAMENT**. Select the exact **0.20mm Standard @X-Max 4** process parent and save a new user process preset named **KEN TEST PROCESS**. These must produce the JSON and INFO pairs in the active user preset folders. Do not overwrite a pre-existing preset with these names. If the exact parents, format or INFO base IDs do not match (QFSA90_26 for filament and GP004 for process), stop; this release is not compatible. Keep the test files in place during installation and rollback.
4. Close QIDI Studio completely and make your own separate backup of the active user preset directories. The app checks tasklist for QIDI Studio-like process names, but this heuristic cannot guarantee all versions/processes are closed.
5. Double-click START_KEN_INSTALLER.bat. Read the popup and click I understand; cancel exits without installing. It searches actual QIDI Studio user profile folders under APPDATA and LOCALAPPDATA for the two saved test pairs; backup and system destinations are excluded. If there are multiple or no matches, use Browse to select the active sibling filament/process folders under the same user profile. The app refuses mismatched anchors.

## Pilot installation (required before bulk selection)

1. Click Install pilot. It installs only the existing KEN SUNLU PETG 0.4 mm filament and KEN 0.20mm Standard 3 Walls 30pct Gyroid 0.4 mm process pairs. No printing is started; the pilot is only a software visibility check, not a recommendation to print SUNLU PETG on every setup.
2. Open QIDI Studio. Select X-Max 4, 0.4 mm, Direct Drive Standard. Verify both pilot names are visible and inspect all inherited/effective settings. If either does not appear or values differ unexpectedly, stop and roll back. Do not assume the profiles are compatible with your spool or hardware.
3. Close Studio again. Check the pilot confirmation box. Select only the desired nozzle, brand and profile types. Preview selected and read the new/identical/conflict counts, then Install selected after confirming.
4. Reopen Studio and verify all selected presets. For actual printing, review material, nozzle, extrusion, plate and printer limits; calibrate and preview a small print. Do not disable safety protections. Always supervise initial tests.
5. eSUN's 22 filament and 18 process cross-printer adaptations are experimental starting points, separately identified in the profile manifest. They are not official factory presets. Prefer a relevant native starting point and inspect the source conversion inventory before selecting them.

## Backup and rollback

Transactions are saved in %LOCALAPPDATA%\KEN QIDI MAX4 Profile Installer\Transactions. Each contains a journal and backup of existing direct files under filament/process (not nested directories).

Use Open reports to locate the transaction. Close Studio and leave the test anchors in place; select Rollback / uninstall, choose a transaction and confirm. Only files recorded as created by that transaction and still matching original hashes are removed. If either member is modified or linked, the pair is protected. Existing files are never deliberately overwritten or deleted.

Normal installation errors trigger attempted rollback. Abrupt termination during the small write/journal gap can leave unrecorded files; compare transaction backup, journal and embedded manifest manually. The app is not a full-folder restore or a substitute for your own backups. It uses a Windows single-instance lock. Do not edit presets or open Studio while a transaction is running.

## Validation and limitations

This installer preserves the v1.0.1 embedded library byte-for-byte (all 519 paired presets and unchanged SHA-256). The pilot remains the SUNLU PETG and KEN 3-wall/30% gyroid pair. Source code and tests are included. The embedded historical validation report records earlier native-format checks, not physical testing. Factory base presets were not independently re-resolved in this revision.

Automated core tests run against temporary Linux folders; see TEST_RESULTS.txt. Python sources compile. Windows GUI, launcher, actual tasklist/taskkill process closing, locking, real QIDI Studio import, slicing and physical printing remain untested here. Process-close tests simulate Windows calls. Test locally before public release. This is an experimental preview, not a security certification. Review source before running, and confirm rights for any contributed/adapted source material before redistribution.

No original private test exports, raw held reference guides, factory profiles, firmware, or third-party archives are included.

## Windows community test status — December 22, 2026

Ken reported a completed MAX 4 installation transaction containing 519 profiles and zero skipped profiles during the v1.0.2/v1.0.3 testing sequence. The v1.0.3 detection correction was subsequently reported done. All 32 automated tests passed, including backup folder exclusion and complete simulated install/rollback. Actual force-close behavior, complete slicer visibility across nozzle sizes, live rollback and physical print validation are not separately confirmed. The profile payload is unchanged from v1.0.1.
