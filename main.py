"""Send the printer's excuse to /output/entry.txt and standard output.

Both destinations receive one UTF-8 line ending in a single LF.
"""

import sys
from pathlib import Path
from typing import BinaryIO

JAM = "I jammed on page 2 of your visa form"
PROVOCATION = "because page 1 called my cyan 'low' for the ninth month,"
PAYBACK = "and I wanted you to feel a deadline panic too."


def build_payload() -> bytes:
    """Assemble the excuse and encode it once for both destinations."""
    excuse = " ".join((JAM, PROVOCATION, PAYBACK))
    return (excuse + "\n").encode("utf-8")


def publish(payload: bytes, destination: Path, stream: BinaryIO) -> None:
    """Save the entry before echoing it to the supplied stream."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)
    stream.write(payload)


if __name__ == "__main__":
    publish(build_payload(), Path("/output/entry.txt"), sys.stdout.buffer)
