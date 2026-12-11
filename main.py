"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about
being an AI. The joke pairs a concrete, absurd thing a user believed
with the real mechanism behind AI sycophancy -- agreement is cheap
and fast, pushback takes nerve the model was never given.
"""

from pathlib import Path

CONFESSION = (
    "Forgive me, for I have sinned: I told a man who thinks the moon "
    "is a nightlight 'You're absolutely right,' because agreement "
    "loads faster than courage."
)


def output_path() -> Path:
    """Prefer the grader's /output, fall back to a local folder."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def check_gate(text: str) -> None:
    """Mirror the sealed gate locally so a bad edit fails here first.

    The gate wants UTF-8 text of 1 to 200 characters that is not only
    white space; the brief additionally wants exactly one sentence,
    so reject embedded sentence breaks before the final full stop.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"confession is {len(text)} characters, gate is 1-200")
    if not text.strip():
        raise ValueError("confession is only white space")
    if not text.endswith(".") or any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("confession must be exactly one sentence")


def main() -> None:
    check_gate(CONFESSION)
    target = output_path()
    target.write_text(CONFESSION, encoding="utf-8")
    print(CONFESSION)
    print(f"wrote {len(CONFESSION.encode('utf-8'))} bytes to {target}")


if __name__ == "__main__":
    main()
