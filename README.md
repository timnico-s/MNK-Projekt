# MNK-Teamprojekt

Ein Python-Paket als Ausgangspunkt für das MNK-Teamprojekt. Es unterstützt Python 3.12, 3.13 und 3.14.

## Virtuelle Umgebung erstellen

### Windows (PowerShell)

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
~~~

### macOS oder Linux

~~~bash
python3.12 -m venv .venv
source .venv/bin/activate
~~~

Danach im Projektordner installieren und starten:

~~~bash
python -m pip install -e ".[dev]"
python -m mnk
~~~

## Spielregeln und Modi

## Architektur

## Spiel-KI

## KI-Experiment

## Performance

## Tests und CI

~~~bash
python -m pytest -q
ruff check .
ruff format --check .
~~~

Die Entwicklungsabhängigkeiten pytest und ruff sind in pyproject.toml unter dem Extra dev eingetragen. GitHub Actions führt Installation, Tests und Ruff-Prüfungen unter Windows und macOS für Python 3.12 bis 3.14 aus.

## Bekannte Einschränkungen