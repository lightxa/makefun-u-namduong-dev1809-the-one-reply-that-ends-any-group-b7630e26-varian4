"""Write the single line group chat entry to entry.txt after validating its length."""

from pathlib import Path

LINE = "Everyone stop. Your moms just joined this chat, and they brought screenshots from 2019."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert len(LINE) <= 140, "entry must be at most 140 characters"

    output_dir = Path("/output") if Path("/output").exists() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
