# SPDX-License-Identifier: GPL-3.0-or-later

"""PyInstaller entry point for the packaged ANNA application."""

from anna.hotspot_editor import main


if __name__ == "__main__":
    raise SystemExit(main())
