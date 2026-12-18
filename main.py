# SPDX-License-Identifier: MIT
import os

ENTRY = """Black Opium-inspired perfume, 50g, 20% concentrate
Weigh on a 0.1g kitchen scale into a glass beaker: vanilla absolute 2.4g, black coffee absolute 1.8g, jasmine absolute 1.4g, orange blossom absolute 1.2g, pear accord (pear-ester blend) 1.0g, pink pepper oil 0.6g, patchouli oil 0.9g, cedarwood oil 0.7g (=10.0g concentrate). Add 40.0g perfumer's alcohol (96% ethanol). Total 50.0g, about 55ml.
Mix: warm sealed absolutes in warm water 5 min to pour. Stir patchouli, cedar, vanilla, coffee first; add jasmine, orange blossom; pear and pink pepper last. Add alcohol slowly, stir 1 min, funnel into dark spray bottle, label date/ingredients.
Macerate cool/dark 3-4 weeks, shake gently every few days, rest 3 days. Coffee-vanilla softens, white flowers round out.
Safety: gloves, ventilate. Flammable: no flames, keep from children, never ingest. Patch test: 1 spray inner elbow, wait 24h; stop if red/itchy/sore. Avoid eyes, broken/freshly shaved skin. Spray lightly; may stain pale fabric."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
