from pathlib import Path

ENTRY = (
    "Homage: 10ml alcohol+drops—top FCF-bergamot3 orange2 mandarin2 "
    "orange-blossom2; heart Turkish-rose4 jasmine3 ylang-ylang2 mimosa1; "
    "base patchouli2 white-musk3 vanilla2 vetiver1 tonka1 opoponax1. "
    "Macerate sealed/dark 4-6wk, shake daily wk1, filter. Patch-test; flammable, no sun."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
