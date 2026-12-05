"""Four-number scoring (PAPER / WORST / NORMAL / BEST).
Only instrument and engineering parameters (noise, sensor specs, isolation, temperature, duty cycle) may differ between the four cases.
Physical constants and hypothesis couplings are never varied. A case without a sourced specification is reported as None (NOT SCORED)."""
from __future__ import annotations
CASES = ("PAPER", "WORST", "NORMAL", "BEST")
def four_number(metric, specs: dict) -> dict:
    """metric: callable(spec) -> number. specs: dict case -> instrument spec (or None when no sourced spec exists)."""
    return {c: (metric(specs[c]) if specs.get(c) is not None else None) for c in CASES}
