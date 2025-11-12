#!/usr/bin/env python3
"""Simulate downloading files with colorful progress output."""

from __future__ import annotations

import random
import string
import sys
import time

# ANSI color codes
RESET = "\033[0m"
GREEN = "\033[32m"
CYAN = "\033[36m"
YELLOW = "\033[33m"

BLOCK_CHAR = "█"
BAR_WIDTH = 40

# Transfer rate: 1 GiB per minute
BYTES_PER_SECOND = (1024 ** 3) / 60.0
MIN_SIZE_MB = 10
MAX_SIZE_MB = 1024


def format_size(megabytes: int) -> str:
    """Return a human friendly size string in MB or GB."""
    if megabytes >= 1024:
        gigabytes = megabytes / 1024
        return f"{gigabytes:.2f} GB"
    return f"{megabytes} MB"


def generate_filename(index: int) -> str:
    """Generate a pseudo-random filename."""
    adjectives = [
        "rapid",
        "silent",
        "mystic",
        "ancient",
        "crimson",
        "lunar",
        "quantum",
        "emerald",
        "frozen",
        "neon",
    ]
    nouns = [
        "archive",
        "dataset",
        "artifact",
        "blueprint",
        "compendium",
        "dispatch",
        "expedition",
        "ledger",
        "manifest",
        "transmission",
    ]
    ext = [".bin", ".dat", ".iso", ".tar", ".img", ".zip"]
    adjective = random.choice(adjectives)
    noun = random.choice(nouns)
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=3))
    return f"{adjective}-{noun}-{index:03d}-{suffix}{random.choice(ext)}"


def iter_fake_files(batch_size: int = 70):
    index = 1
    while True:
        for _ in range(batch_size):
            size_mb = random.randint(MIN_SIZE_MB, MAX_SIZE_MB)
            yield generate_filename(index), size_mb
            index += 1


def render_progress(fraction: float) -> str:
    filled = int(fraction * BAR_WIDTH)
    filled = min(filled, BAR_WIDTH)
    empty = BAR_WIDTH - filled
    percent = int(fraction * 100)
    bar = f"{BLOCK_CHAR * filled}{' ' * empty} {percent:3d}%"
    return bar


def simulate_download(filename: str, size_mb: int) -> None:
    size_bytes = size_mb * 1024 * 1024
    total_duration = size_bytes / BYTES_PER_SECOND
    start_time = time.perf_counter()

    # First line with filename and size
    size_str = format_size(size_mb)
    print(f"{GREEN}{filename}{RESET} {CYAN}{size_str}{RESET}")

    last_rendered_length = 0
    while True:
        elapsed = time.perf_counter() - start_time
        fraction = min(elapsed / total_duration, 1.0) if total_duration > 0 else 1.0
        bar = render_progress(fraction)
        line = f"{YELLOW}{bar}{RESET}"
        padding = max(0, last_rendered_length - len(line))
        sys.stdout.write("\r" + line + (" " * padding))
        sys.stdout.flush()
        last_rendered_length = len(line)
        if fraction >= 1.0:
            break
        time.sleep(0.1)

    # Ensure we end the progress line cleanly
    sys.stdout.write("\r" + line + "\n")
    sys.stdout.flush()


def main() -> None:
    for filename, size_mb in iter_fake_files():
        simulate_download(filename, size_mb)
        print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
