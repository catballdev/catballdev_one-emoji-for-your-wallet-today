"""Deterministic entry writer for the One Emoji for Your Wallet Today competition."""

from pathlib import Path
import os


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt beside this script into entry.txt in the output directory."""
    # Resolve relative to this file so execution works from any working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact UTF-8 bytes and grant world-readable 0644 permissions.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(entry_bytes)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
