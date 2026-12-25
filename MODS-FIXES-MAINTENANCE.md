# Maintaining Mods, Upgrades & Fixes

The public help center is in `docs/mods-fixes/`. GitHub Pages already publishes `docs/`.

- `index.html`: QIDI printer selection and searchable guide index.
- `max4/index.html`: MAX 4 guides.
- `plus5/index.html`: PLUS 5 guides.
- `max4/vent-filter-fan-fix.html`: MAX4-FIX-001.
- `help.css` and `help.js`: shared presentation, guide search and code-copy controls.

## Add a guide

1. Create a descriptive HTML page under the correct printer's folder. Use the first guide as a structural template; do not reuse its printer-specific instructions for a different printer.
2. Give it a stable ID (e.g. MAX4-FIX-002, PLUS5-MOD-001). Document model, version compatibility, symptoms, observations, solution, safety considerations, testing status, date and rollback.
3. Add a static guide card to that printer's index and the main help index. Include `data-guide`, `data-model` (max4 or plus5), and `data-categories` using the existing category labels separated by `|`. Link to the new guide using a relative path. For the first PLUS 5 guide, replace the empty-state panel and add search controls and the no-results element patterned after the MAX 4 page.
4. Update the guide count/description in the main printer selection card, sitemap (with the new canonical URL), and changelog.
5. Check navigation and all code blocks. Keep existing profile archives and download links unchanged.
6. Do not mark a fix verified until the complete proposed procedure has been tested on the specified printer; a manual diagnostic test alone is not full verification.
7. Respect third-party licenses and do not publish private configs, logs, serial numbers, network details, or credentials.

This help center covers QIDI printers only.
