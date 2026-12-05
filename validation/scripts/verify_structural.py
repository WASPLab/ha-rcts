"""Development-only structural validation; no remote schema retrieval."""
import json
import platform
from importlib.metadata import version
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[2]

def require_datetime(checker):
    if 'date-time' not in checker.checkers:
        raise RuntimeError('Date-time checker unavailable; install rfc3339-validator.')
    validator = Draft202012Validator({'type': 'string', 'format': 'date-time'}, format_checker=checker)
    cases = [('2026-12-05T12:00:00Z', True), ('2026-12-05T12:00:00-05:00', True),
             ('2026-02-30T12:00:00Z', False), ('2026-12-05', False),
             ('2026-12-05T12:00:00', False), ('not-a-date', False), ('', False)]
    for value, expected in cases:
        if validator.is_valid(value) != expected:
            raise RuntimeError(f'Date-time preflight failed: {value!r}')
        print(f'PASS date-time {value!r}: expected valid={expected}')

def main():
    checker = FormatChecker()
    require_datetime(checker)
    try:
        require_datetime(FormatChecker(formats=[]))
    except RuntimeError:
        print('PASS missing checker rejected by preflight')
    else:
        raise RuntimeError('Missing checker was not rejected')
    print('Python', platform.python_version())
    for package in ('jsonschema', 'rfc3339-validator', 'referencing'):
        print(package, version(package))
    schemas = {p.name: json.loads(p.read_text()) for p in sorted((ROOT/'schemas').glob('*.schema.json'))}
    registry = Registry().with_resources((name, Resource.from_contents(schema)) for name, schema in schemas.items())
    for name, schema in schemas.items():
        Draft202012Validator.check_schema(schema)
        print('PASS schema', name)
    count = 0
    for p in sorted((ROOT/'examples').rglob('*.json')):
        if 'expected-results' in p.relative_to(ROOT/'examples').parts:
            continue
        name = p.name.replace('.example.json', '.schema.json') if p.name.endswith('.example.json') else 'checkpoint.schema.json'
        Draft202012Validator(schemas[name], registry=registry, format_checker=checker).validate(json.loads(p.read_text()))
        print('PASS example', p.relative_to(ROOT))
        count += 1
    print(f'PASS totals: {len(schemas)} schemas; {count} examples; 7 date-time cases; 1 missing-checker simulation')

if __name__ == '__main__':
    main()
