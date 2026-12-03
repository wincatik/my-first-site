# Nexus — Flet Android project

## Build APK

Requires Python 3.9+ and Android SDK/Flutter-compatible build tools.

```bash
python -m venv .venv
# Linux/macOS
. .venv/bin/activate
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
flet build apk
```

The generated APK will be in the `build/apk` directory.

The original application code is in `main.py`.
