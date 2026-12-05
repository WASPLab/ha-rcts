"""Development-only structural validation; no remote schema retrieval."""
import json
import platform
from importlib.metadata import version
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[2]

import sys
sys.path.insert(0, str(ROOT))
from analytics.core.validator import require_datetime, setup, CASES
from analytics.core.loader import strict_json

def main():
    checker = FormatChecker()
    require_datetime(checker)
    for value, expected in CASES:
        print(f"PASS date-time {value!r}: expected valid={expected}")
    try:
        require_datetime(FormatChecker(formats=[]))
    except RuntimeError:
        print('PASS missing checker rejected by preflight')
    else:
        raise RuntimeError('Missing checker was not rejected')
    print('Python', platform.python_version())
    for package in ('jsonschema', 'rfc3339-validator', 'referencing'):
        print(package, version(package))
    schemas, registry, checker = setup()
    for name in schemas:
        print('PASS schema', name)
    count = 0
    for p in sorted((ROOT/'examples').rglob('*.json')):
        if 'expected-results' in p.relative_to(ROOT/'examples').parts:
            continue
        name = p.name.replace('.example.json', '.schema.json') if p.name.endswith('.example.json') else 'checkpoint.schema.json'
        Draft202012Validator(schemas[name], registry=registry, format_checker=checker).validate(strict_json(p.read_bytes()))
        print('PASS example', p.relative_to(ROOT))
        count += 1
    print(f'PASS totals: {len(schemas)} schemas; {count} examples; 7 date-time cases; 1 missing-checker simulation')

if __name__ == '__main__':
    main()
