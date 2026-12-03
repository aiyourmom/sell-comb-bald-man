import os

# Sell a Comb to a Bald Man in One Line — entry text (116 chars, gate 1-199).
# Chosen candidate: snow boots for a camel — an unexpected absurd pair
# (K4 punishes retelling comb/bald man), real price + real reason (K2),
# dead straight with the laugh in the last few words (K3).
# Gate check: 116 characters, inside the 1-199 window, one line, no trailing newline.
TEXT = "Snow boots for your camel, $39.99 \u2014 the desert drops below freezing at night, and frostbite doesn't check for humps."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
