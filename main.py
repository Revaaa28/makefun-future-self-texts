"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt. Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

TEXT = (
    "Future you here. The plant you bought in 2026 is still alive. "
    "It outlived three phones, two jobs, and your 'I'll water it tomorrow' era. "
    "It has a name now. It hates you."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-200 chars,
    # not only whitespace. Fail loudly here rather than at grading time.
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars, gate is 1-200"
    assert TEXT.strip(), "entry must not be only whitespace"
    TEXT.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote /output/entry.txt ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
