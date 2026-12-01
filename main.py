"""The One-Liner Room: Funniest Programmer Joke entry for make.fun. The validator also rejects any joke that drifts past the 140-character ceiling.

Writes one line of programmer comedy to /output/entry.txt. The joke is
stored in entry.txt next to this file and copied verbatim, so two runs
produce byte-identical output.
"""

from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the line if it fits the bounty gate, else raise.

    The gate is: UTF-8 text, 1 to 140 characters, not only whitespace,
    and a single line — the joke is one line, so a newline would break
    the format. The check runs on every invocation, so a bad entry.txt
    fails loudly instead of submitting a bad line. A joke that lands
    on a shared programmer experience beats a generic pun, so the
    entry is built on a standup everybody has sat through — and the
    punchline only works because the bug quits before the meeting ends.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, over the 140 limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    text = validate(ENTRY.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
