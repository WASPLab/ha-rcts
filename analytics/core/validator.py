"""Shared offline structural validation."""
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource
from .loader import strict_json
ROOT = Path(__file__).resolve().parents[2]
CASES = [('2026-12-05T12:00:00Z', True), ('2026-12-05T12:00:00-05:00', True), ('2026-02-30T12:00:00Z', False), ('2026-12-05', False), ('2026-12-05T12:00:00', False), ('not-a-date', False), ('', False)]

def require_datetime(checker: FormatChecker) -> None:
    """Fail closed if date-time validation is unavailable or incorrect."""
    if 'date-time' not in checker.checkers:
        raise RuntimeError('Date-time checker unavailable; install rfc3339-validator.')
    v = Draft202012Validator({'type': 'string', 'format': 'date-time'}, format_checker=checker)
    for value, expected in CASES:
        if v.is_valid(value) != expected:
            raise RuntimeError('Date-time preflight failed')

def setup() -> tuple[dict, Registry, FormatChecker]:
    """Load and meta-validate local schemas and check format enforcement."""
    checker = FormatChecker()
    require_datetime(checker)
    schemas = {p.name: strict_json(p.read_bytes()) for p in sorted((ROOT / 'schemas').glob('*.schema.json'))}
    for schema in schemas.values():
        Draft202012Validator.check_schema(schema)
    registry = Registry().with_resources(((n, Resource.from_contents(s)) for n, s in schemas.items()))
    return (schemas, registry, checker)

def errors(data: object, name: str = 'checkpoint.schema.json', environment=None) -> list[dict]:
    """Return structural diagnostics without changing the input."""
    schemas, registry, checker = environment or setup()
    v = Draft202012Validator(schemas[name], registry=registry, format_checker=checker)
    return [{'path': list(e.absolute_path), 'message': e.message} for e in v.iter_errors(data)]
