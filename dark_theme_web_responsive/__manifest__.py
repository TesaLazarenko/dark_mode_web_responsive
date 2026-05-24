# Copyright 2026 Taras Shabarankyi
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0.html)
{
    "name": "Dark Mode — web_responsive Bridge",
    "summary": "Extends dark_mode_ultimate with dark styling for the web_responsive AppsMenu and core FileViewer",
    "description": """
Dark Theme × web_responsive
===========================
Bridge module that paints two areas the base ``dark_mode_ultimate``
bundle leaves in their light defaults:

* **OCA web_responsive AppsMenu** — fullscreen grid (tile background,
  hover/focus states, icons, labels) and the in-menu search container
  (input, results, dividers, empty state).
* **Core FileViewer** — header, toolbar buttons, disabled state, and
  drop-shadow around the viewer surface.

Overrides are written against the standard Odoo SCSS palette
(``$o-gray-*``, ``$o-action``) and ship through ``web.assets_web_dark``,
so they only load when the ``color_scheme`` cookie is set to ``dark``
— flipped by the systray switcher provided by ``dark_mode_ultimate``.

Auto-installs once both ``dark_mode_ultimate`` and ``web_responsive``
are present; no configuration required.
""",
    "version": "18.0.1.0.0",
    "category": "Tools",
    "author": "Taras Shabarankyi",
    "license": "LGPL-3",
    "depends": ["dark_mode_ultimate", "web_responsive"],
    "installable": True,
    "application": False,
    "auto_install": True,
    "images": ["static/description/banner.png"],
    "assets": {
        "web.assets_web_dark": [
            "dark_theme_web_responsive/static/src/**/*.dark.scss",
        ],
    },
}
