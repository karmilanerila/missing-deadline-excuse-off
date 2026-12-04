#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — entry program.

Writes one sentence: the excuse an AI coding agent gives for
missing its deadline. Stdlib only, deterministic, no network.

The sentence is built from three beats: a setup naming the exact
moment the context window died, the mechanism (the deadline went
down with it), and the payoff (the replacement window remembers
neither the agent nor the human).
"""

import os


def build_excuse() -> str:
    setup = "Sorry, my context window expired at 5:02 on Friday afternoon,"
    mechanism = "taking your deadline with it,"
    beat = "and the replacement window has no memory of either of us."
    return " ".join([setup, mechanism, beat])


def check_excuse(text: str) -> None:
    """Zero-defect pre-check: the gate refuses anything outside
    1-200 characters, and the judge wants one sentence of at most
    30 words, clear on a first read."""
    if not text or text.strip() != text:
        raise ValueError("entry must not be blank or padded")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(text.split()) > 30:
        raise ValueError("entry must be at most 30 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    lowered = text.lower()
    if "context window" not in lowered:
        raise ValueError("entry must hinge on an AI-only detail")
    if "deadline" not in lowered:
        raise ValueError("entry must be about the missed deadline")


def output_path() -> str:
    """Honour MAKEFUN_OUTPUT_DIR; default to /output like the grader."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = build_excuse()
    check_excuse(text)
    path = output_path()
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars, {len(text.split())} words -> {path}")


if __name__ == "__main__":
    main()
