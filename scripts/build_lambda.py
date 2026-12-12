"""Build the zip package for the public demo on AWS Lambda (Python 3.13, x86_64).

    python scripts/build_lambda.py

Writes build/lambda.zip: the runtime dependencies from requirements.lock as Linux wheels, the
ops_assistant package, config/, the handbook and the cached handbook embeddings (so a new
instance does not pay to embed the handbook again), plus run.sh, which the Lambda Web Adapter
starts. Terraform (infra/terraform) uploads the zip.
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
STAGE = BUILD / "lambda"
ZIP = BUILD / "lambda.zip"
RUN_SH = "#!/bin/sh\nexec python -m ops_assistant.lambda_start\n"


def main() -> int:
    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True)
    pip = [sys.executable, "-m", "pip", "install", "--quiet", "--disable-pip-version-check"]
    # The Python 3.13 runtime runs on Amazon Linux 2023 (glibc 2.34).
    linux = ["manylinux_2_34_x86_64", "manylinux_2_28_x86_64", "manylinux2014_x86_64"]
    target = ["--target", str(STAGE), *[x for tag in linux for x in ("--platform", tag)]]
    wheels = ["--implementation", "cp", "--python-version", "3.13", "--only-binary=:all:"]
    subprocess.run([*pip, *target, *wheels, "-r", str(ROOT / "requirements.lock")], check=True)
    ignore = shutil.ignore_patterns("__pycache__")
    shutil.copytree(ROOT / "src" / "ops_assistant", STAGE / "ops_assistant", ignore=ignore)
    shutil.copytree(ROOT / "config", STAGE / "config")
    shutil.copytree(ROOT / "data" / "handbook", STAGE / "data" / "handbook")
    index = STAGE / "data" / "index"
    index.mkdir(parents=True)
    for cache in (ROOT / "data" / "index").glob("embeddings_*.npz"):
        shutil.copy2(cache, index / cache.name)
    for leftover in STAGE.rglob("__pycache__"):
        shutil.rmtree(leftover, ignore_errors=True)

    if ZIP.exists():
        ZIP.unlink()
    files = sorted(p for p in STAGE.rglob("*") if p.is_file())
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as archive:
        run = zipfile.ZipInfo("run.sh", date_time=(2026, 1, 1, 0, 0, 0))
        run.external_attr = 0o100755 << 16  # executable, or Lambda cannot start it
        archive.writestr(run, RUN_SH)
        for path in files:
            info = zipfile.ZipInfo(path.relative_to(STAGE).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    unzipped = sum(p.stat().st_size for p in files)
    digest = hashlib.sha256(ZIP.read_bytes()).hexdigest()[:16]
    print(f"{ZIP}: {ZIP.stat().st_size / 1e6:.1f} MB zipped, {unzipped / 1e6:.1f} MB unzipped,")
    print(f"{len(files) + 1} files, sha256 {digest}")
    # Lambda limits: 50 MB for a direct upload, 250 MB unzipped.
    return 0 if ZIP.stat().st_size < 50e6 and unzipped < 250e6 else 1


if __name__ == "__main__":
    raise SystemExit(main())
