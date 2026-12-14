import os
from pathlib import Path

LINE = (
    "I asked my AI to make my apology for missing Sunday lunch "
    "sound sincere; Mum replied, 'Lovely. Now say it again without "
    "the bullet points.'"
)


def main():
    assert 1 <= len(LINE) <= 140
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
