from main import LINE

EXPECTED = (
    "By 2027 humans will ship better everyday apps because at 3am, "
    "when yours leaks everyone's photos, somebody human still has to "
    "put their name on the apology."
)


def test_gate():
    assert 1 <= len(LINE) <= 180
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert len(LINE.encode("utf-8")) == len(LINE)
    assert LINE.endswith("apology.")


def test_expected():
    assert LINE == EXPECTED


if __name__ == "__main__":
    test_gate()
    test_expected()
    print(f"PASS chars={len(LINE)} bytes={len(LINE.encode())}")
