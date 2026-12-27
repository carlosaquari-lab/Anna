# ANNA

**ANNA — Interactive Video Activities for Augmentative and Alternative Communication**

ANNA is an open-source desktop application for creating and using interactive video activities in the field of augmentative and alternative communication (AAC).

The software allows professionals to prepare video-based activities in which playback can be interrupted at predefined points to present interactive hotspots and visual supports. ANNA provides separate Professional and User modes and includes optional research-session recording and data export.

## Main features

- Creation and editing of video-based AAC activities.
- Definition of timed pause events within videos.
- Interactive hotspots associated with video pauses.
- Visual supports that can be configured independently from hotspots.
- Navigation between videos and interactive elements.
- Separate Professional and User modes.
- Optional research-session recording.
- Structured storage of interaction events and session summaries.
- Export of research data to CSV.
- Local management of participants for research sessions.
- Demonstration project included with the software.
- English and Spanish interface.

## Version

Release candidate: **ANNA 1.0.1**

ANNA is developed in Python using PySide6/Qt.

## Requirements

### Installing from PyPI

Python 3.12 is recommended for installing ANNA 1.0.1 on Windows. Verify that it is available with:

```powershell
py -3.12 --version
```

Once ANNA 1.0.1 is published, install it from PyPI with:

```powershell
py -3.12 -m pip install anna-aac==1.0.1
```

Then start the installed application with:

```powershell
py -3.12 -m anna
```

Python 3.15 is not compatible with the PySide6 6.11.0 dependency used by ANNA 1.0.1. Using `py -3.12 -m anna` also starts ANNA when the `anna` command is not available on `PATH`.

### Windows executable

A packaged Windows version is planned for the ANNA 1.0.1 release.

The packaged application includes the Python runtime and the libraries required to run ANNA. Users of the packaged version do not need to install Python separately.

Once published, download `ANNA-1.0.1-Windows.zip` from the GitHub Releases section, extract the complete ZIP file, and run `ANNA.exe` from the extracted `ANNA-1.0.1-Windows` folder.

The complete folder must be retained because the executable depends on the libraries and resources distributed with it.

### Running from source

Python 3.12 is recommended.

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Then start ANNA from the project source:

```bash
python -m anna
```

## Demonstration project

ANNA includes a demonstration project that can be used to explore the main workflow without first creating a project from scratch.

The demonstration materials are located in the `anna/demo_project/` directory. Additional information about these materials and their licensing is provided in the documentation contained in that directory.

[Washing Hands demo video](https://youtu.be/I8bxpXBfX40) demonstrates ANNA using the Washing Hands project.

[Vídeo de demostración de Washing Hands](https://youtu.be/I8bxpXBfX40) muestra ANNA en uso con el proyecto Washing Hands.

### Demonstration media

The videos included in the demonstration project were created by the ANNA authors and are distributed under the **Creative Commons Attribution 4.0 International (CC BY 4.0)** license.

**SOAP support image.** Generated with OpenAI using a frame from Video 1 of the *Washing Hands* demonstration project (00:07.267) as the visual basis. Made available under CC BY 4.0 to the extent that applicable rights are held by the ANNA author.

These terms apply only to the corresponding demonstration resources and do not replace the ANNA software license.

## Troubleshooting

**How do I start ANNA, and what if it does not open?** For the Windows ZIP, extract the entire archive and run `ANNA.exe` from the extracted `ANNA-1.0.1-Windows` folder. Keep its files and subfolders together. For PyPI, follow [Installing from PyPI](#installing-from-pypi) with Python 3.12. Use `py -3.12 -m pip show anna-aac` to check that this interpreter can see the installation, then run `py -3.12 -m anna`. If you installed into a virtual environment, use that environment's `python.exe` for both `-m pip` and `-m anna`. If startup still fails, report the installation method and the error shown.

**What if the sample video plays but my video does not?** Open **Help → Open sample project** and click **Play** to compare. If the sample plays, check that your original video is still where the project expects it. If you moved it, restore it to that location and reopen the project. If the file is in place and the problem persists, report whether the sample plays and what happens with your file.

**What if I can see the video but cannot hear it?** Check whether the player is paused and **Continue** is enabled. If so, click **Continue** and check the sound while the video is moving. Compare with the sample project. If the sample has sound, check whether your video has sound in another player. If neither video has sound in ANNA, report that result and whether the same files have sound elsewhere.

**Which video format should I try first?** Start with MP4 containing H.264 video and AAC-LC audio. Playback with sound in `ANNA.exe` was verified for the bundled Washing Hands project and for `sample_anna_ok.mp4`, imported into a new project. These results apply to the files tested.

## Solución de problemas

**¿Cómo inicio ANNA y qué hago si no se abre?** Si usas el ZIP de Windows, extráelo completo y ejecuta `ANNA.exe` desde la carpeta extraída `ANNA-1.0.1-Windows`. Mantén juntos sus archivos y subcarpetas. Para PyPI, sigue los [pasos de instalación](#installing-from-pypi) con Python 3.12. Usa `py -3.12 -m pip show anna-aac` para comprobar que ese intérprete ve la instalación y ejecuta `py -3.12 -m anna`. Si instalaste ANNA en un entorno virtual, usa el mismo `python.exe` del entorno para `-m pip` y `-m anna`. Si sigue sin abrirse, indica el método de instalación y el error que aparece.

**¿Qué compruebo si el vídeo de ejemplo se reproduce pero mi vídeo no?** Abre **Ayuda → Abrir proyecto de ejemplo** y pulsa **Reproducir** para comparar. Si el ejemplo se reproduce, comprueba que tu vídeo sigue en la ubicación que espera el proyecto. Si lo moviste, devuélvelo a esa ubicación y vuelve a abrir el proyecto. Si el archivo está en su sitio y el problema persiste, indica si funciona el ejemplo y qué ocurre con tu archivo.

**¿Qué hago si el vídeo se ve, pero no se oye?** Comprueba si el vídeo está en pausa y el botón **Continuar** está habilitado. Si es así, pulsa **Continuar** y comprueba el sonido mientras avanza el vídeo. Compara el resultado con el proyecto de ejemplo. Si el ejemplo tiene sonido, comprueba si tu vídeo se oye en otro reproductor. Si ninguno se oye en ANNA, indica ese resultado y si los mismos archivos se oyen fuera de ANNA.

**¿Qué formato de vídeo pruebo primero?** Empieza con un MP4 con vídeo H.264 y audio AAC-LC. Se verificó la reproducción con sonido en `ANNA.exe` para el proyecto incluido Washing Hands y para `sample_anna_ok.mp4`, importado en un proyecto nuevo. Estos resultados se aplican a los archivos probados.

## Research data

ANNA can optionally record structured information during research sessions.

Research-session data are stored separately from ANNA project files. Session records may include:

- `session.json`
- `events.jsonl`
- `summary.json`

Research data can also be exported to CSV files for subsequent analysis.

For information about local data storage, participant information, anonymized exports, and privacy-related considerations, see [`DATA_PRIVACY.md`](DATA_PRIVACY.md).

## Testing

ANNA 1.0.1 includes an automated test suite implemented with pytest.

The release candidate was validated on Windows with Python 3.12.16 and Qt in offscreen mode. All **325 automated tests** passed. The suite contains **54 test files**.

The test suite is available in the `tests` directory.

To run the tests:

```bash
python -m pytest -q
```

## Project structure

Key files and directories include:

- `anna/assets/` — application resources.
- `anna/demo_project/` — demonstration project and associated materials.
- `licenses/` — licensing information for distributed resources.
- `packaging/` — packaging and executable-validation utilities.
- `tests/` — automated test suite.
- `ANNA.spec` — PyInstaller configuration for the Windows distribution.
- `DATA_PRIVACY.md` — information about data storage and research-session data.
- `RESOURCE_INVENTORY.md` — inventory of distributed resources.
- `THIRD_PARTY_NOTICES.txt` — third-party notices.
- `requirements.txt` — runtime Python dependencies.
- `requirements-dev.txt` — development and testing dependencies.

## License

ANNA software is distributed under the **GNU General Public License v3.0 or later (GPL-3.0-or-later)**.

See [`LICENSE`](LICENSE) for the complete license text.

Demonstration media and third-party components may be subject to separate licensing terms. See [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt), [`RESOURCE_INVENTORY.md`](RESOURCE_INVENTORY.md), and the `licenses` directory for additional information.

## Support and issues

Problems, reproducible bugs, and other software-related issues can be reported through the GitHub Issues section of this repository.

When reporting a problem, please include the ANNA version, Windows version, a description of the issue, and the steps required to reproduce it when possible.

## Citation

Citation information and the archived release DOI will be added after publication of the ANNA 1.0.1 release.
