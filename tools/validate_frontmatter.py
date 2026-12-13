#!/usr/bin/env python3
"""Strict YAML-frontmatter validator for Threshold Kit SKILL.md files.

Born 2026-12-13 from an external review finding: ten published skills
carried unquoted descriptions containing ": ", which is invalid YAML,
so spec-enforcing loaders could reject them. This script is the
release-process guard against a recurrence. See
VALIDATOR-COMMISSIONING.md beside this file for its falsifiable claim,
tripwire, stranger test, and review date.

What it checks, per SKILL.md found under the given roots:
  ERRORS (exit 1 if any):
    - file does not start with a `---` frontmatter delimiter line
    - no closing `---` delimiter line
    - frontmatter is not parseable as strict YAML (duplicate keys
      included: a repeated key is an error, not a silent override)
    - frontmatter is not a mapping
    - `name` or `description` missing, not a string, or empty
    - `name` not a valid slug (lowercase letters, digits, single
      hyphens; no leading/trailing hyphen; max 64 chars)
    - `description` longer than 1024 chars
  WARNINGS (exit 0 unless --strict-warnings):
    - `name` does not match the containing folder's name (the house
      convention is name == folder == slug, but a deliberate rename
      in flight should warn, not block)
    - unexpected frontmatter keys beyond name/description

Usage:
    python3 validate_frontmatter.py [ROOT ...] [--strict-warnings]

With no ROOT, walks the kit's files/ tree (this script's parent's
parent: publication/ -> files/), covering every set and every
publication package. A ROOT may also be a single SKILL.md file.

Exit codes: 0 = clean (warnings allowed unless --strict-warnings),
1 = validation errors (or warnings under --strict-warnings),
2 = the validator itself could not run (e.g. PyYAML missing, a root
that does not exist, or no SKILL.md found -- an empty walk is a
broken invocation, never a pass).

Requires PyYAML (`pip install pyyaml`); there is deliberately no
hand-rolled fallback parser, because a lenient parser is exactly the
failure this guard exists to catch.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print(
        "ERROR: PyYAML is not installed; the validator cannot run. "
        "Install it with: pip install pyyaml",
        file=sys.stderr,
    )
    sys.exit(2)

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KNOWN_KEYS = {"name", "description"}


class StrictLoader(yaml.SafeLoader):
    """SafeLoader that rejects duplicate mapping keys."""


def _no_duplicates(loader: yaml.SafeLoader, node: yaml.MappingNode, deep: bool = False):
    keys = [k.value for k, _ in node.value]
    dupes = sorted({k for k in keys if keys.count(k) > 1})
    if dupes:
        raise yaml.YAMLError(f"duplicate frontmatter key(s): {', '.join(dupes)}")
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)


StrictLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _no_duplicates
)


def extract_frontmatter(text: str) -> tuple[str | None, str | None]:
    """Return (frontmatter_text, error). Exactly one is not None."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "file does not start with a '---' frontmatter delimiter"
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), None
    return None, "no closing '---' frontmatter delimiter"


def validate_file(path: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for one SKILL.md."""
    errors: list[str] = []
    warnings: list[str] = []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [f"cannot read as UTF-8: {exc}"], warnings

    fm_text, err = extract_frontmatter(text)
    if err:
        return [err], warnings

    try:
        data = yaml.load(fm_text, Loader=StrictLoader)
    except yaml.YAMLError as exc:
        # Collapse PyYAML's multi-line report to its informative core.
        detail = " ".join(str(exc).split())
        return [f"invalid YAML frontmatter: {detail}"], warnings

    if not isinstance(data, dict):
        return [f"frontmatter is not a mapping (got {type(data).__name__})"], warnings

    for field in ("name", "description"):
        value = data.get(field)
        if value is None:
            errors.append(f"missing required field '{field}'")
        elif not isinstance(value, str):
            errors.append(f"field '{field}' is not a string (got {type(value).__name__})")
        elif not value.strip():
            errors.append(f"field '{field}' is empty")

    name = data.get("name")
    if isinstance(name, str) and name.strip():
        if len(name) > 64:
            errors.append(f"name is {len(name)} chars (max 64)")
        if not SLUG_RE.match(name):
            errors.append(
                f"name {name!r} is not a valid slug "
                "(lowercase letters, digits, single hyphens)"
            )
        elif name != path.parent.name:
            warnings.append(
                f"name {name!r} != folder {path.parent.name!r} "
                "(house convention: name == folder == slug)"
            )

    description = data.get("description")
    if isinstance(description, str) and len(description) > 1024:
        errors.append(f"description is {len(description)} chars (max 1024)")

    extra = sorted(set(data) - KNOWN_KEYS)
    if extra:
        warnings.append(f"unexpected frontmatter key(s): {', '.join(extra)}")

    return errors, warnings


def collect(roots: list[Path]) -> tuple[list[Path], list[str]]:
    files: list[Path] = []
    problems: list[str] = []
    for root in roots:
        if not root.exists():
            problems.append(f"root does not exist: {root}")
        elif root.is_file():
            files.append(root)
        else:
            files.extend(sorted(root.rglob("SKILL.md")))
    # De-duplicate while keeping order (overlapping roots).
    seen: set[Path] = set()
    unique = []
    for f in files:
        resolved = f.resolve()
        if resolved not in seen:
            seen.add(resolved)
            unique.append(f)
    return unique, problems


def main(argv: list[str]) -> int:
    strict_warnings = "--strict-warnings" in argv
    args = [a for a in argv if a != "--strict-warnings"]
    if any(a.startswith("-") for a in args):
        print(f"ERROR: unknown option(s): {' '.join(a for a in args if a.startswith('-'))}",
              file=sys.stderr)
        print(__doc__.split("Usage:")[1].split("Exit codes:")[0].strip(), file=sys.stderr)
        return 2

    if args:
        roots = [Path(a) for a in args]
    else:
        # publication/validate_frontmatter.py -> files/
        roots = [Path(__file__).resolve().parent.parent]

    files, problems = collect(roots)
    if problems:
        for p in problems:
            print(f"ERROR: {p}", file=sys.stderr)
        return 2
    if not files:
        print(f"ERROR: no SKILL.md found under: {', '.join(str(r) for r in roots)}",
              file=sys.stderr)
        return 2

    n_errors = 0
    n_warnings = 0
    for path in files:
        errors, warnings = validate_file(path)
        for e in errors:
            print(f"ERROR   {path}: {e}")
        for w in warnings:
            print(f"WARNING {path}: {w}")
        n_errors += len(errors)
        n_warnings += len(warnings)

    print(
        f"Checked {len(files)} SKILL.md file(s): "
        f"{n_errors} error(s), {n_warnings} warning(s)."
    )
    if n_errors:
        print("FAIL: invalid frontmatter must not ship.", file=sys.stderr)
        return 1
    if strict_warnings and n_warnings:
        print("FAIL: warnings treated as errors (--strict-warnings).", file=sys.stderr)
        return 1
    print("OK: all frontmatter valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
