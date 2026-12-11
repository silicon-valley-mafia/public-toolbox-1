
from pathlib import Path
from email.parser import BytesParser
import hashlib
import json
import math
import re
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
WHEEL_DIR = ROOT / "wheels" / "cairosvg"
OUTPUT_DIR = ROOT / "wheels" / "cairosvg-bundle"
ARCHIVE = Path.home() / "cairosvg-wheels.tar.xz"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
PART_DIR = OUTPUT_DIR / "parts"
PART_DIR.mkdir(exist_ok=True)

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()

wheels = sorted(WHEEL_DIR.glob("*.whl"))
if len(wheels) != 9:
    raise SystemExit(f"Expected 9 wheels, found {len(wheels)}")

packages = {}
wheel_hashes = {}

for wheel in wheels:
    with zipfile.ZipFile(wheel) as z:
        bad = z.testzip()
        if bad:
            raise SystemExit(f"Corrupt wheel {wheel.name}: {bad}")

        metadata_files = [
            n for n in z.namelist()
            if n.endswith(".dist-info/METADATA")
        ]
        if len(metadata_files) != 1:
            raise SystemExit(f"Invalid metadata in {wheel.name}")

        metadata = BytesParser().parsebytes(z.read(metadata_files[0]))
        name = normalize(metadata["Name"])
        packages[name] = metadata["Version"]
        wheel_hashes[wheel.name] = sha256(wheel.read_bytes())

required = {
    "cairosvg", "cairocffi", "cffi", "cssselect2",
    "defusedxml", "pillow", "pycparser",
    "tinycss2", "webencodings"
}
missing = required - packages.keys()
if missing:
    raise SystemExit(f"Missing packages: {sorted(missing)}")

if packages["cffi"] != "2.1.1":
    raise SystemExit(f"Unexpected cffi version: {packages['cffi']}")

# Create a deterministic archive containing only wheel files.
with tarfile.open(ARCHIVE, "w:xz", preset=6) as tar:
    for wheel in wheels:
        info = tar.gettarinfo(str(wheel), arcname=wheel.name)
        info.uid = info.gid = 0
        info.uname = info.gname = ""
        info.mtime = 0
        with wheel.open("rb") as f:
            tar.addfile(info, f)

# Verify archive contents and sizes.
with tarfile.open(ARCHIVE, "r:xz") as tar:
    names = sorted(tar.getnames())
    if names != sorted(w.name for w in wheels):
        raise SystemExit("Archive contents do not match wheel inventory")

archive_bytes = ARCHIVE.read_bytes()
total = len(archive_bytes)

# Distribute bytes evenly; every part must be 200 KB–900 KB.
count = math.ceil(total / 850_000)
base, remainder = divmod(total, count)
sizes = [base + (1 if i < remainder else 0) for i in range(count)]

if any(size < 200_000 or size > 900_000 for size in sizes):
    raise SystemExit(f"Part sizes outside allowed range: {sizes}")

for old in PART_DIR.glob("*.part"):
    old.unlink()

parts = []
offset = 0

for i, size in enumerate(sizes):
    chunk = archive_bytes[offset:offset + size]
    offset += size
    filename = f"cairosvg-wheels.tar.xz.part{i:03d}"
    (PART_DIR / filename).write_bytes(chunk)
    parts.append({
        "name": filename,
        "size": len(chunk),
        "sha256": sha256(chunk)
    })

manifest = {
    "bundle": ARCHIVE.name,
    "archive_size": total,
    "archive_sha256": sha256(archive_bytes),
    "part_count": len(parts),
    "parts": parts,
    "packages": packages,
    "wheel_sha256": wheel_hashes
}

(OUTPUT_DIR / "MANIFEST.json").write_text(
    json.dumps(manifest, indent=2) + "\n",
    encoding="utf-8"
)

print("VALIDATION PASSED")
print("Packages:", json.dumps(packages, sort_keys=True))
print("Archive:", ARCHIVE)
print("Archive bytes:", total)
print("Archive SHA256:", sha256(archive_bytes))
print("Parts:", len(parts))

for part in parts:
    print(f'{part["name"]} | {part["size"]} | {part["sha256"]}')

print("Manifest:", OUTPUT_DIR / "MANIFEST.json")
