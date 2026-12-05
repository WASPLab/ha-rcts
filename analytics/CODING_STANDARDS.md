# Analytics coding standards

Use PEP 8 formatting, descriptive names, explicit control flow, shared constants, and typed public interfaces with docstrings describing guarantees. Comments explain intent. Separate policy, validation, resolution, measurement and reporting. Prefer small independently testable rule functions with normative rule IDs. Distinguish input, environment and internal failures. Never infer a pass from unavailable evidence. Preserve public interfaces unless explicitly approved; distinguish refactoring from intentional correctness changes and test both. Preliminary file identity checks improve diagnostics; exclusive creation enforces overwrite protection. Preserve source records. Avoid unnecessary dependencies.

These are requirements for ongoing development, not a certification of current compliance.
