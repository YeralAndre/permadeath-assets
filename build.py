#!/usr/bin/env python3
import hashlib, pathlib, sys, zipfile

version = sys.argv[1] if len(sys.argv) > 1 else "v1.0.0"
pack_dir = pathlib.Path("pack")
out_dir = pathlib.Path("dist")
out_dir.mkdir(exist_ok=True)
out_zip = out_dir / f"permadeath-pack-{version}.zip"

with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for path in sorted(pack_dir.rglob("*")):
        if path.is_file():
            z.write(path, path.relative_to(pack_dir).as_posix())

sha1 = hashlib.sha1(out_zip.read_bytes()).hexdigest()
print(f"ZIP:  {out_zip} ({out_zip.stat().st_size / 1024 / 1024:.2f} MB)")
print(f"SHA1: {sha1}")
