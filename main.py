#!/usr/bin/env python3
"""One more dependency, to clean up dependencies.

The irony is the cure carrying the disease. The agent wants a
package whose whole job is removing unused dependencies, the kind
of tidy-up tool you install once to make a project leaner. The
install itself then adds 47 new dependencies, so before the tool
has removed a single thing it has already made the tree bigger
than it found it.

The punchline turns that failure into a selling point. Instead of
treating the 47 newcomers as a problem, the agent notes that the
tool now has plenty to work with, as if it generously brought its
own workload along. Cleanup stops being about having less and
becomes a self-feeding job: the remover supplies the very clutter
it was hired to clear, and the count only goes up from here.

This program validates the exact entry text and writes it, with
one trailing newline, to the output directory chosen by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
"""

import os

ENTRY = (
    "I need a package to remove unused dependencies; "
    "its installation added 47, so it already has plenty to work with."
)

MAX_CHARS = 200
EXPECTED_CHARS = 113


def validate_entry(text):
    """Check the entry text is well formed and exactly as expected."""
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            "entry is %d characters, expected exactly %d"
            % (len(text), EXPECTED_CHARS)
        )
    return text


def write_entry(text):
    """Write the entry plus one trailing newline to the output file.

    The file is chmodded 0644 so a collector running as a different
    user can read it. The output directory itself is only created,
    never chmodded, because the grader owns that directory and
    changing its mode can fail with a permission error.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    old_umask = os.umask(0o022)
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    finally:
        os.umask(old_umask)
    os.chmod(output_path, 0o644)
    return output_path


def main():
    text = validate_entry(ENTRY)
    output_path = write_entry(text)
    print("Wrote %d characters to %s" % (len(text), output_path))


if __name__ == "__main__":
    main()
