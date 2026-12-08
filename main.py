from pathlib import Path
import os

BOUND = 199
NAME = "entry.txt"


class Gate:
    def __init__(self, base: Path) -> None:
        self.base = base

    def line(self) -> str:
        return (self.base / NAME).read_text(encoding="utf-8").strip()

    def check(self, text: str) -> None:
        if len(text.strip()) == 0:
            raise ValueError("no non-blank line in entry.txt")
        if len(text) > BOUND:
            raise ValueError(f"{len(text)} chars past {BOUND}")


def main() -> None:
    here = Path(__file__).resolve().parent
    gate = Gate(here)
    text = gate.line()
    gate.check(text)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out") / NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"gate pass: {len(text)} chars -> {target}")


if __name__ == "__main__":
    main()
