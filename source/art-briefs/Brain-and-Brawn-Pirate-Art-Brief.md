# Brain & Brawn: Pirate: art brief

Every image below is already placed in the PDFs at exactly this pixel size, so a finished file with the same name and size drops in with no layout change. Keep key detail away from the outer 5% of the frame.

**Style line (append to every prompt):** stark black-and-white ink illustration, no gray and no color, heavy crosshatching, stippling and bold solid blacks, in the gritty engraved look of pirate-adventure engravings and woodcuts. White background, no text, no border.

| File | Size (px) | Ratio | Where |
|---|---|---|---|
| cover.png | 1229 × 1280 | 0.96:1 | Rules PDF cover, large centre panel |
| heroes.png | 1618 × 971 | 1.67:1 | Rules, section 'What Is Brain & Brawn?' |
| portraits.png | 1598 × 698 | 2.29:1 | Rules, section 'Making a Character' |
| steward.png | 1619 × 960 | 1.69:1 | Rules, section 'Running the Game' |
| fight.png | 2172 × 315 | 6.90:1 | Rules, 'Combat' banner (very wide and short) |
| loot.png | 2172 × 493 | 4.41:1 | Rules, 'Gear and Treasure' banner (wide) |
| qbanner.png | 2172 × 340 | 6.39:1 | Players Reference, top banner (very wide and short) |
| sketch.png | 1099 × 1403 | 0.78:1 | Players Reference, 'Making a Character' (tall) |
| blade.png | 1774 × 807 | 2.20:1 | Players Reference, 'On Your Turn' |
| boons.png | 1598 × 950 | 1.68:1 | Players Reference, 'Boons' |
| nat1.png | 1254 × 1254 | 1.00:1 | Players Reference, beside 'Natural 1' (square) |
| rest.png | 1983 × 793 | 2.50:1 | Players Reference, 'Damage and Rest' (wide) |


Status: no Pirate art exists yet. The books print each slot as a dashed box showing its Midjourney prompt until `art/<file>.png` is in place; the placeholders hold the Rules at 9 pages, Players Reference at 4 and Stewards Reference at 1. Follow `midjourney-prompts.md` (one engraved style, `--sref` on every prompt, banners generated at 4:1, process before it goes in `art/`), then swap the placeholder boxes in `rules.html`, `qr.html`, `ref.html` and `cover.html` for `<img src="art/<file>.png">`, as in the other settings. Batch the swaps into one rebuild.

## Prompts

### heroes.png (Pirate crew around a table)
A rough crew of pirates crowded around a barrel-head table in a lantern-lit tavern back room, covered in charts, rum bottles, dice and coins, a ship's wheel on the wall, everyone leaning in to plan a dangerous voyage. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 3:2 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### portraits.png (Four portraits)
A row of four head-and-shoulders portraits in simple box frames: a scarred quartermaster with an eyepatch, a sly navigator with a brass compass, a grinning gunner with a powder-black face, a wild-eyed mystic with shells in her hair. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 3:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### cover.png (Cover)
Front view of a pirate crew on a ship's quarterdeck at dusk, a captain with a cutlass, a surgeon with a bag, a navigator with a spyglass, a hooded mystic, black sails and a storm behind them, ragged torn-paper edges. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 1:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### referee.png (The Steward)
A shadowed Steward behind a tall folding screen scrawled with sea charts and cannon scars, only eyes under a tricorn and hands visible, scattered dice, a stack of pieces of eight, a skull and a guttering lantern. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 3:2 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### fight.png (Boarding fight)
A boarding fight on a ship's deck seen side-on as one long frieze: sailors swinging across on ropes, cutlasses clashing, cannon smoke, torn sails, the clash running edge to edge. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 4:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### loot.png (Plunder)
A cave floor piled with plunder: spilled pieces of eight, doubloons, a skull in a tricorn, a flintlock pistol, keys, a lantern and an overflowing sea chest, a pair of eyes glinting in the dark behind the pile. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 4:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### qbanner.png (Harbor skyline)
A flat harbor skyline silhouette stretched wide: tall ships' masts, a lighthouse, a fort, a gibbet, rocks and gulls circling under a full moon, a thin stippled strip of water along the bottom. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 4:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### sketch.png (Hero sketch)
A full-length pirate adventurer standing front-on in a patched coat and tricorn, with a baldric, a cutlass, a flintlock and a satchel, plus small side studies around the figure like a character sheet: a lantern, a rope coil, a sea chest, a hand gripping a cutlass, two face studies. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 2:3 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### blade.png (Crossed blades)
A symmetrical emblem: a cutlass crossed over a worn open Bible, a skull on one side, a candle in a tin holder on the other, a few dice and coins at the base. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 3:2 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### boons.png (A boon)
A single weathered bare hand cradling a crackling bolt of energy, veins of light running up the wrist under a rolled sleeve, sea spray and wet planks below. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 3:2 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### nat1.png (Natural 1)
One oversized black twenty-sided die mid-roll landing on 1, numbers in white, on a scarred ship's table with a puddle of spilled rum, a musket ball and a torn playing card. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 1:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### rest.png (Aftermath)
A quiet aftermath on an empty beach: a wrecked rowboat, scattered hats and pistols, a skeleton in a ripped coat beside a half-buried chest, a ruined fort in the distance and a lone gull. Stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks. White background, no text, no border. --ar 3:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame

### refbanner.png (Stewards Reference banner, 4.5:1)
A still life on a ship's table: a tricorn hat, a skull, a lantern, a rolled sea chart, scattered dice and a mug, a wide low banner. stark black-and-white engraved illustration, heavy crosshatching, stippling and bold solid blacks, pure white background, no text, no border. --ar 4:1 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame
