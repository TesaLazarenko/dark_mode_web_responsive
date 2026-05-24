# odoo_apps

Workspace of custom Odoo 18 addons, with a local `odoo.conf` and launcher
for running them against a development database.

## Requirements

- **Odoo 18** on `PATH`. The default `addons_path` in `odoo.conf` assumes
  the Debian package layout (`/usr/lib/python3/dist-packages/odoo/addons`);
  edit it for source checkouts, virtualenvs, or other distros.
- **PostgreSQL** reachable with the credentials in `odoo.conf` (user `odoo`,
  password `odoo`). The role needs `CREATEDB` so Odoo can spin up databases
  on first install.
- `dark_mode_ultimate` and OCA `web_responsive` on the addons path — neither
  is vendored here.

## Usage

```bash
./run.sh                                           # start with defaults
./run.sh -d mydb -i dark_theme_web_responsive      # create mydb, install module
./run.sh -d mydb -u dark_theme_web_responsive \
         --dev=reload,qweb,xml,assets              # live-reload during dev
```

Arguments after `run.sh` are forwarded to `odoo`. Filestore and logs land
under `.local/` and can be wiped to reset local state.

## Layout

```
.
├── odoo.conf                    # server config (port 8069, db odoo_apps_demo)
├── run.sh                       # launches odoo with this conf + addons path
└── dark_theme_web_responsive/   # dark-mode bridge addon
```

Any module placed at the repo root is on the addons path automatically.

## Addons

### `dark_theme_web_responsive`

Bridge that paints the two areas `dark_mode_ultimate` leaves in their light
defaults:

- **`web_responsive` AppsMenu** — fullscreen grid (tiles, hover/focus,
  icons, labels) and the search container (input, results, dividers,
  empty state).
- **Core `FileViewer`** — header, toolbar buttons, disabled state, viewer
  drop-shadow.

Overrides use the standard Odoo SCSS palette (`$o-gray-*`, `$o-action`) and
ship through `web.assets_web_dark`, so they only load when the
`color_scheme` cookie is `dark` (set by the `dark_mode_ultimate` systray
switcher).

`auto_install = True` — it activates the moment both dependencies are on
the addons path.

**Depends on:** `dark_mode_ultimate`, `web_responsive`

## License

LGPL-3.0-or-later. © 2026 Taras Shabaranskyi.
