# Brain & Brawn art slots and the aspect ratios to generate

Generate at the ratio in the table and the art needs little or no cropping. Midjourney outputs for these ratios come out at about 2000 px on the long side, which is enough for print at the sizes below.

Rules of thumb:
- Pick from this table instead of inventing a new shape. Odd shapes mean heavy cropping.
- For banners, ask for a "wide horizontal band with the action along the middle" and add `--ar 4:1`.
- A banner slot may crop 15 to 20 percent from the top and bottom (5:1 slot, 5.5:1 strip). Keep important detail in the middle 60 percent of the height.
- Do not crop sideways. Banners always run the full width of the heading they sit under.
- On the page, size each slot from the art: width 100 percent, height set by the ratio. Rebuild and check the page counts after any change.

| Slot | Generate at | Slot on the page | Notes |
|---|---|---|---|
| Rules cover | `--ar 1:1` | about 0.96:1 | Centered subject, white margin |
| Tavern, "What is" | `--ar 3:2` | 1.67:1 | Keep detail off the outer 5 percent |
| Portraits strip | `--ar 3:1` | 3.1:1 | Four portraits across |
| GM screen | `--ar 3:2` | 1.69:1 | |
| Combat banner | `--ar 4:1` | 5:1 | Action along the middle |
| Loot banner | `--ar 4:1` | 4.4:1 | |
| Ruins strip (Players Reference) | `--ar 4:1` | 5.5:1 | Skyline along the middle |
| Steward's banner | `--ar 4:1` | 4.5:1 | |
| Goblins, d20, other spot art | `--ar 1:1` | square | Pure white background, no scenery |
| Module cover | `--ar 1:1` | square | Tagline and tier sit outside the art |

Midjourney prompt reminders: use `--no color, gray wash, text, border, frame`, add the style reference on every prompt, and do not use a character reference when you need a clean white background.
