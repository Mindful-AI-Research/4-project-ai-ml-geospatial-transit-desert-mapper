"""Export a read-only "bundle" for the FabiWay app (a separate repository).

The app never imports this package and never reads raw data. It reads only the files written here:
``parameter_status.json``, ``files_present.json``, ``bundle_manifest.json`` and, when they exist,
``sector_audit.json``, ``rankings_status.json``, ``ranking_*.csv`` and ``map/index.html``.
Nothing is computed here: files are copied as they are. A missing output is simply not copied.
"""
from __future__ import annotations

import datetime as dt
import json
import shutil
from pathlib import Path

from .config import ROOT, load_paths
from .pipeline import stage_status

SCHEMA_VERSION = 1
DISCLAIMER = (
    "Analytical result based on open data and on parameters approved by the author. "
    "It does not measure service quality and does not replace field assessment."
)


def _copy_if_exists(source: Path, target: Path, copied: list[str], root_out: Path) -> None:
    if source.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        copied.append(target.relative_to(root_out).as_posix())


def build_bundle(root: Path = ROOT, out_dir: Path | None = None, overwrite: bool = False,
                 params_path: str | Path | None = None) -> list[Path]:
    """Write the bundle and return the files written. Refuses to replace an existing bundle file
    unless ``overwrite`` is True."""
    root = Path(root)
    out = Path(out_dir) if out_dir else root / "bundle"
    paths = load_paths()
    status = stage_status(root, params_path)
    targets = {
        "parameter_status.json": status["parameters"],
        "files_present.json": status["files_present"],
    }
    if not overwrite:
        existing = [name for name in targets if (out / name).exists()]
        if existing:
            raise FileExistsError(f"{existing} already exist in {out}; use --overwrite to replace them")
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name, payload in targets.items():
        (out / name).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        written.append(out / name)

    copied: list[str] = []
    audit_dir = root / paths["reports"]["audit_dir"]
    rank_dir = root / paths["reports"]["rankings_dir"]
    _copy_if_exists(audit_dir / "sector_audit.json", out / "sector_audit.json", copied, out)
    _copy_if_exists(rank_dir / "rankings_status.json", out / "rankings_status.json", copied, out)
    for name in ("ranking_accessibility.csv", "ranking_people_affected.csv"):
        _copy_if_exists(rank_dir / name, out / name, copied, out)
    _copy_if_exists(root / paths["processed"]["map_html"], out / "map" / "index.html", copied, out)
    written.extend(out / rel for rel in copied)

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "created_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "source_project": "São Paulo Transit Desert Mapper",
        "files_copied": sorted(copied),
        "disclaimer": DISCLAIMER,
    }
    (out / "bundle_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    written.append(out / "bundle_manifest.json")
    return written
