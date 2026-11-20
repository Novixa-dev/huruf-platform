"""Legacy .doc extraction: convert to DOCX with LibreOffice (headless), then use the DOCX path."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

from ..model import ExtractionError, RawDocument
from .docx import extract_docx


def convert_to_docx(path: Path, out_dir: Path, *, timeout: int = 180) -> Path:
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise ExtractionError("libreoffice_missing", "install LibreOffice to convert .doc files")
    with tempfile.TemporaryDirectory(prefix="huruf-lo-profile-") as profile:
        try:
            subprocess.run(
                [
                    soffice,
                    f"-env:UserInstallation=file://{profile}",
                    "--headless",
                    "--convert-to",
                    "docx",
                    "--outdir",
                    str(out_dir),
                    str(path),
                ],
                check=True,
                capture_output=True,
                timeout=timeout,
            )
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            raise ExtractionError("conversion_failed", type(exc).__name__) from exc
    converted = out_dir / f"{path.stem}.docx"
    if not converted.exists():
        raise ExtractionError("conversion_failed", "LibreOffice produced no output")
    return converted


def extract_doc(path: Path) -> RawDocument:
    with tempfile.TemporaryDirectory(prefix="huruf-doc-") as tmp:
        raw = extract_docx(convert_to_docx(path, Path(tmp)))
    raw.format = "doc"
    raw.warnings.append("converted_from_doc")
    return raw
