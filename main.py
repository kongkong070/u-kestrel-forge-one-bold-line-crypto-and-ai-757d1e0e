#!/usr/bin/env python3
"""One bold line: a crypto and AI prediction for 2027."""

import os
from pathlib import Path

PREDICTION = (
    "By Dec 2027, AI agents will make over half of stablecoin "
    "transactions, paying each other per API call for inference "
    "and data \u2014 software, not people, becomes crypto's largest "
    "user class."
)


def validate(text: str) -> str:
    """Enforce the gate: one non-empty line of 1 to 200 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"prediction is {len(text)} characters, limit is 200")
    if not text.strip():
        raise ValueError("prediction must not be only white space")
    return text


def output_dir() -> Path:
    configured = os.environ.get("OUTPUT_DIR", "/output")
    return Path(configured)


def clear_children(directory: Path) -> None:
    # The grader bind-mounts the output directory, so remove only
    # its children and never the directory itself.
    if not directory.exists():
        directory.mkdir(parents=True, exist_ok=True)
        return
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()


def main() -> None:
    destination = output_dir()
    clear_children(destination)
    (destination / "entry.txt").write_text(validate(PREDICTION), encoding="utf-8")


if __name__ == "__main__":
    main()
