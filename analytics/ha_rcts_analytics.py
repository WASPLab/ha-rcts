"""AN01 validation-only command; metrics are not implemented."""
import argparse
import json
import platform
from importlib.metadata import version
from pathlib import Path

from core.config import (PHASE, SUPPORTED_VERSIONS, TRACKED_PACKAGES,
                         ELIGIBILITY_BLOCKED, ELIGIBILITY_PRE_ERRL)
from core.loader import read_input, strict_json


def _empty_report() -> dict:
    """Initialize blocked eligibility; unavailable checks do not imply failure."""
    return {
        "phase": PHASE,
        "eligibility": ELIGIBILITY_BLOCKED,
        "metrics_available": False,
        "environment": {"python": platform.python_version()},
        "structural": None,
        "contextual": [],
    }


def _check_versions(data: object) -> None:
    if not isinstance(data, dict):
        raise ValueError("Checkpoint must be a JSON object")
    found = {key: data.get(key) for key in SUPPORTED_VERSIONS}
    if found != SUPPORTED_VERSIONS:
        raise ValueError(f"Unsupported versions: expected {SUPPORTED_VERSIONS}, found {found}")


def run(path: str | Path) -> dict:
    """Return diagnostics without modifying input or calculating metrics.

    Unexpected exceptions are captured at this application boundary, not
    classified as invalid research records. Unavailable rules remain explicit.
    """
    report = _empty_report()
    category = "input_error"
    try:
        raw, report["input_sha256"] = read_input(path)
        data = strict_json(raw)
        _check_versions(data)
        report["versions"] = {key: data[key] for key in SUPPORTED_VERSIONS}
        category = "environment_error"
        report["environment"].update({name: version(name) for name in TRACKED_PACKAGES})
        # Deferred imports allow dependency failures to appear in diagnostics.
        from core.validator import errors as structural_errors, setup
        from core.contextual import validate as contextual_checks

        environment = setup()
        category = "internal_error"
        issues = structural_errors(data, environment=environment)
        report["structural"] = {"status": "fail" if issues else "pass", "errors": issues}
        if issues:
            return report
        report["contextual"] = contextual_checks(data)
        if not any(result["status"] == "fail" for result in report["contextual"]):
            report["eligibility"] = ELIGIBILITY_PRE_ERRL
    except Exception as exc:
        report["error"] = f"{type(exc).__name__}: {exc}"
        report["error_category"] = category
    return report


def _is_same_file(source: Path, destination: Path) -> bool:
    """Improve diagnostics for aliases; exclusive creation enforces safety."""
    if source.resolve() == destination.resolve():
        return True
    return source.exists() and destination.exists() and source.samefile(destination)


def _write_report(report: dict, destination: Path) -> None:
    # Exclusive creation prevents overwriting even after the preliminary check.
    with destination.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")


def main() -> int:
    """Run the CLI and return its documented exit status."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--output", type=Path, default=Path("validation.json"))
    args = parser.parse_args()
    try:
        if _is_same_file(args.checkpoint, args.output):
            parser.error("Output must not overwrite input")
        report = run(args.checkpoint)
        _write_report(report, args.output)
    except (OSError, RuntimeError) as exc:
        parser.error(str(exc))
    print(report["eligibility"], args.output)
    return 0 if report["eligibility"] == ELIGIBILITY_PRE_ERRL else 1


if __name__ == "__main__":
    raise SystemExit(main())
