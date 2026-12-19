#!/usr/bin/env python3
"""Check the structure and check digit of a German Leitweg-ID.

Usage: python3 leitweg_check.py 04011000-1234512345-06

The check digit uses ISO 7064, Modulo 97-10. This checks the format only,
not whether the ID belongs to a real authority.
"""

import re
import sys

PATTERN = re.compile(r"^(\d{2,12})(?:-([0-9A-Z]{1,30}))?-(\d{2})$")


def check_digit(coarse: str, fine: str) -> str:
    digits = "".join(str(int(c, 36)) if c.isalpha() else c for c in coarse + fine)
    return f"{98 - (int(digits) * 100) % 97:02d}"


def check(leitweg_id: str) -> tuple[bool, str]:
    value = leitweg_id.strip().upper()
    if len(value) > 46:
        return False, f"Zu lang: {len(value)} Zeichen, erlaubt sind höchstens 46."
    match = PATTERN.match(value)
    if not match:
        return False, (
            "Falscher Aufbau. Erwartet: Grobadressierung (2-12 Ziffern), "
            "optional Feinadressierung (bis 30 Ziffern/Großbuchstaben), "
            "Prüfziffer (2 Ziffern), getrennt durch Bindestriche."
        )
    coarse, fine, given = match.group(1), match.group(2) or "", match.group(3)
    expected = check_digit(coarse, fine)
    if given != expected:
        return False, f"Prüfziffer stimmt nicht: angegeben {given}, erwartet {expected}."
    return True, "Aufbau und Prüfziffer sind korrekt."


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2
    ok, message = check(sys.argv[1])
    print(("GÜLTIG: " if ok else "UNGÜLTIG: ") + message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
