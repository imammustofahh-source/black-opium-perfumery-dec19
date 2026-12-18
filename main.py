import os

TEXT = """Black Coffee Vanilla, 50 g, Numbered Steps, 20% Blend
Inspired by public Black Opium notes; not the original formula.
Ingredients (50 g): perfumer's alcohol 40 g; vanilla fragrance oil 3 g; black coffee 2 g; jasmine 1 g; orange blossom 1 g; pear 1 g; cedar 1 g; pink pepper 0.5 g; patchouli 0.5 g.
1. Weigh oils into a clean glass bottle. 2. Add alcohol slowly, cap, shake 1 minute. 3. Label with date and ingredients.
Macerate dark and cool 2-4 weeks; shake daily week 1, then weekly. Coffee and vanilla lead, white flowers soften, pear and pink pepper sparkle, patchouli and cedar ground it.
Fix: if coffee smells bitter, cure 1 extra week; next batch swap 1 g vanilla for 1 g cedar if too sweet.
Safety: patch test inner elbow 24 hours. Avoid eyes and broken skin; stop if irritation. Flammable: keep from flame, heat and children."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
