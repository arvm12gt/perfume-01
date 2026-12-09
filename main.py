import os

ENTRY = (
    "30ml inspired-by: 27ml perfumer alcohol; drops top orange6 mandarin5 "
    "bergamot5 orange-blossom4, heart Turkish rose8 jasmine6 ylang4 mimosa3, "
    "base patchouli5 white-musk5 vanilla4 vetiver2 tonka3 opoponax2. "
    "Macerate dark 4wks, shake daily wk1, chill/filter. Patch-test; flammable."
)


def check(entry):
    notes = ("orange", "mandarin", "bergamot", "rose", "jasmine",
             "patchouli", "vanilla", "opoponax", "Macerate", "Patch-test")
    assert 1 <= len(entry) <= 280
    assert all(note in entry for note in notes)


def main():
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
