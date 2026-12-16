import os
import re

# The bed's excuse, in its own voice: blanket, pillow, and Monday conspire.
LINE = (
    "I tried to let you up, but the blanket formed a union, "
    "the pillow demanded custody of your head, and Monday was "
    "waiting outside with a clipboard."
)


def main():
    # Gate self-check: one line, 1-280 chars, single sentence.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    sentences = re.findall(r"[.!?](?:\s|$)", LINE)
    assert len(sentences) == 1, "entry must be a single sentence"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read back and verify exactly what was written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry does not match"
    assert "\n" not in written and 1 <= len(written) <= 280


if __name__ == "__main__":
    main()
