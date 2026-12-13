# Commissioning note — validate_frontmatter.py

*Built 2026-12-13, in response to an external review of the Threshold
Kit (GPT-6.3 Astra, §6) which found ten published `SKILL.md` files
with invalid YAML frontmatter — unquoted descriptions containing
`: ` — and recommended: "I would put a frontmatter validator in the
release process immediately." The ten files were repaired the same
morning (folded scalars, wording preserved); this validator is the
guard against recurrence. It lives in `tools/`; run it before any publish.*

## Falsifiable claim

Running `python3 validate_frontmatter.py` (no arguments) walks every
`SKILL.md` under the kit's `files/` tree — all sets and all
publication packages — and exits nonzero, naming each offender, if
any file's frontmatter is not strict YAML, is not a mapping, lacks a
non-empty string `name` or `description`, has an invalid slug name,
or exceeds the spec length limits (name ≤ 64, description ≤ 1024).
Duplicate keys are errors, not silent overrides. A `name` that
differs from its folder, or an unexpected frontmatter key, is a
warning (fatal only under `--strict-warnings`). An empty walk or a
missing root exits 2: a broken invocation never reads as a pass.

## Tripwire

Any of these proves it broken and it must be fixed or retired, not
worked around:

- A `SKILL.md` with an unquoted `: ` in its description passes.
- The walk count drops below the number of `SKILL.md` files actually
  under `files/` (compare `find files -name SKILL.md | wc -l`).
- It exits 0 on a nonexistent root or an empty tree.
- A spec-enforcing loader rejects a file this validator passed, for a
  frontmatter reason.

## Stranger test

Run 2026-12-13 against a throwaway tree in `/tmp` holding four
synthetic skills: one with the original defect (unquoted colon in
description), one with a duplicate `name` key, one missing
`description`, and one correct folded-scalar file. Result: exit 1,
all three broken files named with their specific errors, the good
file passed alone with exit 0, and a nonexistent root exited 2. The
real tree the same day: 36 `SKILL.md` files checked, 0 errors,
0 warnings, exit 0.

A cold reader's check, any time: copy any skill folder to `/tmp`,
break its description with an unquoted colon, and run
`python3 validate_frontmatter.py /tmp/<copy>` — it must fail loudly
and name the file.

## Review date

2027-01-11 (with the seeing-somebody bundle review). At review:
confirm the validator is actually being run in the release process
— a guard nobody runs is theater — and whether warnings should
become errors.
