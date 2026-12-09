"""How to make Madam Moiselle perfume at home — an inspired-by recipe.

Entry for make.fun's "How to Make Madam Moiselle Perfume" bounty.
The program writes one short DIY recipe to entry.txt in the harness
output directory. The recipe follows the scent's public notes — top:
orange, mandarin, bergamot, orange blossom; heart: Turkish rose,
jasmine, ylang ylang, mimosa; base: patchouli, white musk, vanilla,
vetiver, tonka, opoponax — with proportions, a maceration step and a
safety note, all inside the 280-character gate.
"""

import os

RECIPE = (
    "Madam Moiselle: 10ml alcohol + top 3 orange, 2 mandarin, "
    "2 bergamot, 2 orange blossom; heart 2 Turkish rose, 2 jasmine, "
    "1 ylang ylang, 1 mimosa; base 2 patchouli, 2 white musk, 1 vanilla, "
    "1 vetiver, 1 tonka, 1 opoponax. Rest 4 wks, filter. Patch-test; "
    "never use oils neat."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 280


def recipe():
    """Return the recipe, word for word.

    It must stay one line of 1-280 characters: the gate refuses
    anything longer, blank, or split across lines.
    """
    text = RECIPE
    assert "\n" not in text, "the recipe must be one line"
    assert text.strip(), "the recipe must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "the recipe must fit the gate"
    return text


def save_recipe(directory):
    """Write the recipe to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the recipe and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(recipe())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_recipe(output_dir)


if __name__ == "__main__":
    main()
