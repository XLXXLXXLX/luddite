#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thin wrapper delegating to `framework/engine/kb_core.py`."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRAMEWORK_DIR = ROOT / "framework"
if str(FRAMEWORK_DIR) not in sys.path:
    sys.path.insert(0, str(FRAMEWORK_DIR))

from engine.kb_core import KBEngine, export_compat_symbols  # noqa: E402

_ENGINE = KBEngine(ROOT)
globals().update(export_compat_symbols(_ENGINE))

if __name__ == "__main__":
    raise SystemExit(_ENGINE.run_cli())
