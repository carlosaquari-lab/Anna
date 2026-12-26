# Reproducible technical commands

## Recommended interpreter

ANNA — Interactive Video Activities for AAC must be run and verified with Python 3.12 through the Windows launcher:

```powershell
py -3.12 hotspot_editor.py
```

## Tests

```powershell
py -3.12 -m pytest
```

## Dependencies

Runtime dependencies:

```powershell
py -3.12 -m pip install -r requirements.txt
```

Development and test dependencies:

```powershell
py -3.12 -m pip install -r requirements-dev.txt
```

## Environment note

If `py -3.12` does not appear in `py -0p`, install or register Python 3.12 before running ANNA or the Qt test suite. Do not use the Visual Studio Python 3.9 installation as the reference environment for this project.
