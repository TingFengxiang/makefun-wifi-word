"""Prepare the text entry for the Wi-Fi speed competition."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")
ENTRY = "Carrier-pigeon. My video call just mailed itself yesterday."


def ensure_parent(destination: Path) -> None:
    """Create any missing directories along the destination path."""
    directory = destination.parent
    directory.mkdir(parents=True, exist_ok=True)


def write_entry(destination: Path, text: str) -> None:
    """Write the exact UTF-8 bytes and report any incomplete write."""
    ensure_parent(destination)
    payload = text.encode("utf-8")
    written = destination.write_bytes(payload)
    if written != len(payload):
        raise OSError(f"Wrote {written} of {len(payload)} bytes to {destination}")


def main() -> None:
    """Produce the file the competition judge reads."""
    write_entry(ENTRY_PATH, ENTRY)


if __name__ == "__main__":
    main()
