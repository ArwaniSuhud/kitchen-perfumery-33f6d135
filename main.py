import os

TEXT = """Kitchen Perfumery: Inspired by Black Opium (not the original formula)
30 g batch, about 30 ml, 18% fragrance.
Weigh on a 0.01 g kitchen scale into a clean glass bottle:
Vanilla absolute 1.50 g
Coffee CO2 extract 1.20 g
Jasmine absolute 0.60 g
Orange blossom absolute 0.50 g
Patchouli oil 0.50 g
Cedarwood oil 0.50 g
Pear accord 0.40 g
Pink pepper CO2 extract 0.20 g
Perfumer's alcohol (food-grade ethanol 96%) 24.60 g
Total 30.00 g.
Mix: add patchouli, cedarwood, vanilla and coffee first, swirl. Add jasmine, orange blossom, pear and pink pepper, swirl again. Pour in alcohol slowly, cap, shake 1 minute.
Macerate: keep dark and cool 2-4 weeks, shake daily in week 1. Rest 2 days, then filter through a coffee filter if cloudy. Bottle in dark glass.
Patch test: one drop on inner elbow, wait 24 hours. Stop if red or itchy. Do not spray on broken skin or near eyes. Flammable: keep from flame. Not for children.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
