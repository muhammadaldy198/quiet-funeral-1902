"""Write one dying-phone line to /output/entry.txt.

Pure standard library, deterministic, no network.
"""

import os

LINE = "At 3%, I ring inside your jacket at Grandma's funeral, your boss's name echoing off the coffin until Mom answers for the family."


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text and text == text.strip()
    assert len(text.encode("utf-8")) == len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
