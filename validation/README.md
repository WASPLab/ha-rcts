# Development validation setup

From the repository root, in a Python virtual environment:

```bash
python -m pip install -r validation/requirements.txt
python validation/scripts/verify_structural.py
```

Both `jsonschema` and `rfc3339-validator` are required for this development check. FormatChecker alone may silently accept unregistered formats. The script checks registration and positive/negative behavior before validating schemas and examples with local references. A missing-checker simulation tests the failure path. Record the printed dependency versions and results. These dependencies are not required for basic AI-assisted use. Expected metric fixtures and incomplete templates are not research record instances and are excluded. This script does not establish contextual or intellectual correctness. Earlier reports are not retroactively evidence of format enforcement unless their environment was verified.
