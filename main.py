"""Kitchen Perfumery: beginner DIY perfume inspired by Black Opium's public notes.

Writes one recipe text (<=1000 characters) to /output/entry.txt.
Stdlib only. Locally, if /output is not writable, writes ./output/entry.txt.
"""
import os

ENTRY = """Black Opium-inspired EDP, 30g (12% scent). Weigh (0.1g scale) into glass bottle:
26.4g perfumer's alcohol (96% ethanol/SDA)
1.0g vanillin + 0.2g ethyl vanillin (vanilla)
0.7g coffee CO2 extract (black coffee)
0.2g jasmine absolute
0.2g orange blossom absolute
0.3g ethyl 2-methylbutyrate 10% in alcohol (pear, buy pre-diluted)
0.2g pink pepper oil
0.4g light patchouli oil
0.4g Atlas cedarwood oil
Total 30.0g.
Steps: 1) Add vanillins to alcohol; cap, swirl in warm (not hot) water until dissolved\u2014never over flame. 2) Add patchouli, cedar, coffee, jasmine, orange blossom; swirl. 3) Add pink pepper, pear last; cap, shake 1 min. Label date/ingredients. 4) Macerate 3 weeks cool/dark, shake daily week 1, rest 3-4 days; if cloudy, coffee-filter into dark spray bottle.
Safety: flammable\u2014no flame; keep from eyes/children. Gloves, ventilate, follow supplier/IFRA limits. Patch test 1 spray inner elbow, wait 24h; stop if red/itchy. Avoid broken skin."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
