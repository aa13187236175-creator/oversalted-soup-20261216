"""Save the oversalted soup: a 120-word rescue plan in /output/entry.txt."""

import os

TEXT = """1. Ladle out and reserve 2 cups of salty broth; it is your
seasoning bank, not waste.
2. Add 3 cups hot water plus 1 cup unsalted stock or milk.
Stir, simmer 3 minutes, taste.
3. Stir in 1 tablespoon lemon juice or vinegar and 1 teaspoon
sugar; acid and sweetness push saltiness back.
4. Add bulk that drinks salt: a drained can of beans or 2 cups
frozen peas and corn. Simmer 5 minutes.
5. Finish with 2 tablespoons butter or olive oil and fresh
herbs. Taste; add reserved broth by the spoon only if flat.
Why it works: dilution lowers salt concentration, new bulk
absorbs it, and acid, fat and sugar rebalance perception."""


def main():
    words = len(TEXT.split())
    assert words <= 120, words
    assert 1 <= len(TEXT) <= 780, len(TEXT)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(TEXT + "\n")
    print(target, len(TEXT), words)


if __name__ == "__main__":
    main()
