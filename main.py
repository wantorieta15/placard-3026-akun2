"""Placard from 3026: a museum wall card from the year 3026 explaining
one ordinary 2026 household object to future archaeologists.

Reviser rewrite (Akun 2): the single sentence is assembled from named
fragments instead of one literal constant, and length + digest are
checked before anything is written. Output is byte-identical to the
builder version. Pure standard library only.
"""

import hashlib
import os

EXPECTED_LENGTH = 236
EXPECTED_DIGEST = (
    "86b1fd3cd4b19a4f4a8ff39c877fbf6bf4a6868d52f42eff3167dffed940940c"
)

# Named fragments of the placard sentence, in display order.
FRAGMENT_SUBJECT = "Robot vacuum cleaner, 2026:"
FRAGMENT_FORM = "a flat disc that roamed the home alone,"
FRAGMENT_MAPPING = "mapping rooms it never understood,"
FRAGMENT_MISHAPS = "bumping chair legs and swallowing charging cables"
FRAGMENT_RESCUE = "until its owner freed it from beneath the sofa"
FRAGMENT_REST = "and returned it to its dock to rest."


def _tidy(text):
    """Collapse any stray whitespace so fragments join with one space."""
    return " ".join(text.split())


def assemble():
    """Build the placard sentence from its named fragments."""
    parts = [
        FRAGMENT_SUBJECT,
        FRAGMENT_FORM,
        FRAGMENT_MAPPING,
        FRAGMENT_MISHAPS,
        FRAGMENT_RESCUE,
        FRAGMENT_REST,
    ]
    return _tidy(" ".join(parts))


def _check_length(text):
    """Fail loudly if the assembled sentence is not exactly 236 chars."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            "placard length %d, expected %d" % (len(text), EXPECTED_LENGTH)
        )
    return text


def _check_digest(text):
    """Fail loudly if the assembled sentence hashes differently."""
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_DIGEST:
        raise ValueError("placard sha256 mismatch: %s" % digest)
    return text


def resolve_output_dir():
    """Where entry.txt goes: env override, else the harness /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text):
    """Write text directly to entry.txt (no atomic rename) and chmod 644."""
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = _check_digest(_check_length(assemble()))
    write_entry(text)


if __name__ == "__main__":
    main()
