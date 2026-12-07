"""Read-only capture of five KX UI test screenshots from the owner's Samsung.
Reads only app-private screenshots created by FirstRunWizardTest; no credentials.
"""
from pathlib import Path
import subprocess
from PIL import Image

OUT = Path(__file__).resolve().parent
ADB = Path(r"D:\Android\sdk\platform-tools\adb.exe")
SERIAL = "R9ZR20HWHQY"
PACKAGE = "com.knoux.kxprivatevpn"
NAMES = ("01-welcome.png", "02-wireguard.png", "03-trust.png", "04-access.png", "05-login.png")
if not ADB.is_file():
    raise SystemExit(f"ADB not found: {ADB}")
for name in NAMES:
    target = OUT / name
    command = [
        str(ADB), "-s", SERIAL, "exec-out", "run-as", PACKAGE,
        "cat", "cache/kx-first-run-evidence/" + name,
    ]
    with target.open("wb") as fd:
        proc = subprocess.run(command, stdout=fd, stderr=subprocess.PIPE, timeout=35)
    if proc.returncode:
        target.unlink(missing_ok=True)
        raise SystemExit(f"Capture failed for {name}: {proc.stderr.decode(errors='replace')[:300]}")
    with Image.open(target) as im:
        im.verify()
    with Image.open(target) as im:
        print(f"{name}: {im.width}x{im.height} {target.stat().st_size} bytes")
