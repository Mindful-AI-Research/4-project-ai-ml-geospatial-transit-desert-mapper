"""app_bundle writes status files, copies only existing outputs and never overwrites silently."""
from __future__ import annotations

import json

import pytest

from transit_deserts.app_bundle import SCHEMA_VERSION, build_bundle


def test_bundle_without_outputs_has_status_files_and_a_manifest(tmp_path):
    out = tmp_path / "bundle"
    written = build_bundle(tmp_path, out)
    names = {p.name for p in written}
    assert {"parameter_status.json", "files_present.json", "bundle_manifest.json"} <= names
    manifest = json.loads((out / "bundle_manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema_version"] == SCHEMA_VERSION
    assert manifest["files_copied"] == []
    assert not (out / "sector_audit.json").exists()


def test_existing_outputs_are_copied_unchanged(tmp_path):
    audit = tmp_path / "reports" / "audit"
    audit.mkdir(parents=True)
    (audit / "sector_audit.json").write_text('{"population": {}}', encoding="utf-8")
    out = tmp_path / "bundle"
    build_bundle(tmp_path, out)
    assert (out / "sector_audit.json").read_text(encoding="utf-8") == '{"population": {}}'
    manifest = json.loads((out / "bundle_manifest.json").read_text(encoding="utf-8"))
    assert manifest["files_copied"] == ["sector_audit.json"]


def test_existing_bundle_is_not_replaced_without_overwrite(tmp_path):
    out = tmp_path / "bundle"
    build_bundle(tmp_path, out)
    with pytest.raises(FileExistsError):
        build_bundle(tmp_path, out)
    build_bundle(tmp_path, out, overwrite=True)
