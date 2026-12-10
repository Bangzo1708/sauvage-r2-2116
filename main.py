import os

ENTRY = """Sauvage-inspired DIY (original, not Dior's formula): 30 ml, ~20% w/v.
Weigh (0.01 g scale): bergamot FCF essential oil 2.70 g, lavender essential oil 1.80 g, ambroxan powder 1.20 g, Sichuan pepper essential oil 0.12 g, vanilla absolute 0.12 g, star anise essential oil 0.06 g (total 6.00 g).
1) Dissolve ambroxan + vanilla in 10 ml perfumer's ethanol 96% in glass, swirling until clear; gentle warm-water bath if needed, never flame.
2) Add lavender, Sichuan pepper, star anise, swirling; add bergamot last.
3) Top to 30.0 ml with ethanol 96%, cap, shake.
4) Macerate 14 days cool/dark, shake daily; rest 48 h before use. If cloudy, chill 24 h, paper-filter into amber spray bottle.
Safety: ventilate; ethanol flammable, no flame/heat. Store capped in amber glass away from sun/children. Patch-test inner elbow 24 h; stop if irritated. Avoid eyes/broken skin. Follow supplier/IFRA limits; FCF bergamot lowers phototoxicity risk.
"""

def main():
    path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
