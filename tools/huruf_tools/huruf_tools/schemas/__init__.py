"""Bundled JSON schemas (package data)."""

from __future__ import annotations

import json
from functools import lru_cache
from importlib.resources import files

HBIF_SCHEMA_FILE = "hbif-1.0.schema.json"


@lru_cache(maxsize=1)
def load_hbif_schema() -> dict:
    return json.loads(files(__name__).joinpath(HBIF_SCHEMA_FILE).read_text(encoding="utf-8"))
