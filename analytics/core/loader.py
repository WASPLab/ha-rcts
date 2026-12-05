"""Strict, non-mutating JSON input."""
import hashlib
import json
import math
from pathlib import Path
from typing import Any


def strict_json(raw: bytes) -> Any:
    """Reject duplicate keys, invalid UTF-8 and non-finite numbers."""
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"Duplicate JSON key: {key}")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError(f"Non-standard JSON constant: {value}")

    def finite(value):
        number = float(value)
        if not math.isfinite(number):
            raise ValueError("Non-finite JSON number")
        return number

    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                      parse_constant=invalid, parse_float=finite)


def read_input(path: str | Path) -> tuple[bytes, str]:
    """Read once and hash the exact bytes, even if parsing later fails."""
    raw = Path(path).read_bytes()
    return raw, hashlib.sha256(raw).hexdigest()


def load(path: str | Path) -> tuple[Any, str]:
    """Return parsed JSON and its original byte hash."""
    raw, digest = read_input(path)
    return strict_json(raw), digest
