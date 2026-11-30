"""Command line: ``python -m transit_deserts <stage> [options]``.

The ``app-bundle`` stage copies existing outputs into ``bundle/`` for the FabiWay app (separate repository).
A blocked stage prints a clear message and exits with code 2. No traceback for approvals.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .config import ROOT
from .errors import ParameterNotApproved, SchemaError, StageBlocked

STAGES = ("status", "audit", "metrics", "rankings", "exploratory", "map", "app-bundle")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="transit_deserts", description=__doc__)
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (default: detected)")
    parser.add_argument("--overwrite", action="store_true", help="replace existing outputs")
    parser.add_argument("--params", type=Path, default=None, help="alternative parameters.yaml")
    parser.add_argument("--lang", choices=("en", "pt"), default="en", help="default language of the map")
    parser.add_argument("--simplify-m", type=float, default=20.0, help="map display simplification in meters")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    from . import pipeline

    try:
        if args.stage == "status":
            print(json.dumps(pipeline.stage_status(args.root, args.params), indent=2))
            return 0
        if args.stage == "audit":
            written = pipeline.stage_audit(args.root, args.overwrite)
        elif args.stage == "metrics":
            written = pipeline.stage_metrics(args.root, args.overwrite, args.params)
        elif args.stage == "rankings":
            written = pipeline.stage_rankings(args.root, args.overwrite, args.params)
        elif args.stage == "app-bundle":
            from .app_bundle import build_bundle

            written = build_bundle(args.root, None, args.overwrite, args.params)
        elif args.stage == "exploratory":
            written = pipeline.stage_exploratory(args.root, args.overwrite)
        else:
            written = pipeline.stage_map(args.root, args.overwrite, args.lang, args.simplify_m)
    except (StageBlocked, ParameterNotApproved) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2
    except (SchemaError, FileNotFoundError, FileExistsError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    for path in written:
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
