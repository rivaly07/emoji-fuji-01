"""One emoji, one dream vacation: Mount Fuji (U+1F5FB)."""

import hashlib
import os
import unicodedata

ENTRY = "\U0001F5FB"


def build_entry(value=ENTRY):
    """Return the validated entry as UTF-8 bytes.

    Rules from the bounty: exactly one emoji, 1..8 UTF-8 bytes, and not
    whitespace-only.
    """
    if not isinstance(value, str) or value == "":
        raise ValueError(
            "entry must be a single emoji string, e.g. ENTRY = \"\\U0001F5FB\""
        )

    if len(value) != 1:
        raise ValueError(
            "entry must be exactly one codepoint, got %d" % len(value)
        )

    if value.isspace() or value.strip() == "":
        raise ValueError("entry must not be whitespace-only")

    kind = unicodedata.category(value)
    if kind in ("Cn", "Cs", "Co"):
        raise ValueError("entry must be an assigned character, got category %r" % kind)

    if unicodedata.category(value) == "Cc":
        raise ValueError("entry must not be a control character")

    encoded = value.encode("utf-8")
    if not 1 <= len(encoded) <= 8:
        raise ValueError(
            "entry must be 1..8 UTF-8 bytes, got %d" % len(encoded)
        )

    return encoded


def main():
    payload = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    print("wrote", path)
    print("bytes:", len(payload))
    print("sha256:", hashlib.sha256(payload).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
