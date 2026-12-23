# One Image Prompt That Always Works

![MakeFun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)
![Rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/Joppy26/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rank.svg)
![Reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/Joppy26/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/reward.svg)

Entry for the MakeFun bounty: [One Image Prompt That Always Works](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Running `main.py` writes exactly two lines to `/output/entry.txt` (or `./entry.txt` when `/output` does not exist), 134 characters total including the newline between them, with no trailing newline:

```
[subject], eye-level candid photo, low light from left, long soft shadow right, muted colors, film grain
Long soft shadow to the right
```

## Why it works

Swap `[subject]` for a person, an animal, an object, or a place and every other word still applies. There are no generic quality words, only concrete, checkable choices: an eye-level candid photo, muted colors, and film grain. The one forced detail is the long soft shadow to the right. A shadow is something almost any subject can cast, and because the prompt also fixes the light as low and from the left, that shadow is physically coherent rather than decorative. One consistent light direction is what makes the generated picture read as a single believable scene instead of a subject pasted onto a background.
