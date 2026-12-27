# ANNA Resource Inventory

This document describes the main resources distributed with ANNA 1.0.1 and their licensing status.

## Software and documentation license

Copyright © 2026 Carlos Máñez-Carvajal

ANNA — Interactive Video Activities for AAC is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or any later version.

SPDX identifier: `GPL-3.0-or-later`.

This license applies to the ANNA source code and original documentation unless otherwise stated in a specific file. It does not automatically apply to videos, images, or other resources subject to separate terms. These materials are governed by the licenses or declarations specified in this inventory and in the demonstration project documentation.

| Path / resource | Type | Use | Source | Author / origin | License or terms | Status |
|---|---|---|---|---|---|---|
| `anna/demo_project/videos/VID_20260906_121554.mp4` | Video | Washing Hands demonstration project | Original video | ANNA authors | CC BY 4.0 | Distributable |
| `anna/demo_project/videos/VID_20260906_121715.mp4` | Video | Washing Hands demonstration project | Original video | ANNA authors | CC BY 4.0 | Distributable |
| `anna/assets/supports/images/support_85c3b242f5bd4db49e9c6d543860c8cc.png` | Image | SOAP support in Washing Hands | Video 1 frame at 00:07.267 | Generated with OpenAI | CC BY 4.0 to the extent that applicable rights are held by the ANNA author | Made available under the stated terms |
| Hotspot tool icons | Generated icons | Select/move, edit, delete, rectangle, and ellipse tools | Generated at runtime using `QPainter` in `hotspot_editor.py` | ANNA authors | Same license as the ANNA source code | Distributable |
| Mode-switching icons | Generated icons | Entering User mode and returning to Professional mode | Generated at runtime using `QPainter` in `hotspot_editor.py` | ANNA authors | Same license as the ANNA source code | Distributable |
| Playback icons | Standard Qt resources | Video play, pause, and stop controls | `QStyle.StandardPixmap` | The Qt Company and contributors | Applicable Qt/PySide6 licensing terms | Distributable subject to the Qt license |

## Publication status

The two videos included in the Washing Hands demonstration project were created by the ANNA authors and are distributed under the Creative Commons Attribution 4.0 International (CC BY 4.0) license, separately from the GPL license covering the software.

**SOAP support image.** Generated with OpenAI using a frame from Video 1 of the *Washing Hands* demonstration project (00:07.267) as the visual basis. Made available under CC BY 4.0 to the extent that applicable rights are held by the ANNA author.

The interface icons do not depend on external image files: they are either generated using ANNA's own code or obtained at runtime from standard Qt resources.

Resources not required by the demonstration project are not included in the public distribution.

Resources used by the demonstration project are retained in the locations required by the current ANNA version so that the demonstration project can be opened and used directly.
