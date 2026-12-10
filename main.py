from pathlib import Path

LINE = "By 2027 humans will ship better everyday apps because at 3am, when yours leaks everyone's photos, somebody human still has to put their name on the apology."


def main() -> None:
    assert 1 <= len(LINE) <= 180 and LINE.strip() and "\n" not in LINE and "\r" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
