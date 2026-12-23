#!/usr/bin/env python3
"""Write the two-line MakeFun entry to entry.txt.

Line 1 is a reusable image-generation prompt: swap [subject] for almost
anything and the rest still applies. Line 2 names the one concrete visual
detail the prompt forces. The whole file must stay within 140 characters,
including the newline between the lines and with no trailing newline.
"""

import os

# The forced detail is the long soft shadow falling to the right: it works
# for people, objects, animals, and places alike. Naming the light as low
# and from the left makes that shadow physically coherent instead of a
# decoration, so the picture reads as one believable scene.
ENTRY = (
    "[subject], eye-level candid photo, low light from left, "
    "long soft shadow right, muted colors, film grain\n"
    "Long soft shadow to the right"
)


def main() -> None:
    # Prefer /output when the runner provides it; otherwise write locally.
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(os.getcwd(), "entry.txt")

    # newline="" keeps the single "\n" exact on every platform, and the
    # text itself carries no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
