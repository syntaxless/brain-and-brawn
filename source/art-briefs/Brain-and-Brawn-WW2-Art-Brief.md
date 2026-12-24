# Brain & Brawn: WW2: art brief and Midjourney prompts

The WW2 setting was built from the Modern book layout with its words changed, and **the art in `source/books/ww2/art/` is placeholder plates, not final art.** Every plate carries its own file name and pixel size. Replace each with finished art of the same name and size and the layout does not move (page counts hold at Rules 9, Players Reference 4, Stewards Reference 1).

**Process** (author's rule): Midjourney, one engraved style, add the project style reference to every prompt, default `--v 9`. Then grayscale, sharpen, resize to the slot, cut to 8 gray levels. The exact recipe is in `midjourney-prompts.md`. Banners are generated at 4:1; the page crops them to the slot ratio. Art fills the full width of its column or header.

**Style reference on every prompt:** `--sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png`

**Style line (end of every prompt):** Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border.

**Keep the tone of a tabletop adventure game:** frightened villagers, tense standoffs, clever tricks. No gore and no real insignia.

| File | Size (px) | Slot | Generate at |
|---|---|---|---|
| cover.png | 1229 x 1280 | Rules cover | `--ar 1:1` |
| heroes.png | 1618 x 971 | Rules, What Is Brain & Brawn | `--ar 3:2` |
| portraits.png | 1598 x 698 | Rules, Making a Character | `--ar 3:1` |
| referee.png | 1619 x 960 | Rules, Running the Game | `--ar 3:2` |
| fight.png | 2176 x 544 (shown 5:1) | Rules, Combat banner | `--ar 4:1` |
| loot.png | 2172 x 493 | Rules, Gear and Treasure banner | `--ar 4:1` |
| qbanner.png | 2176 x 544 (shown 5.5:1) | Players Reference top banner | `--ar 4:1` |
| sketch.png | 1300 x 1403 | Players Reference, Making a Character | `--ar 1:1` |
| blade.png | 1774 x 807 | Players Reference, On Your Turn | `--ar 2:1` |
| boons.png | 1536 x 1024 | Players Reference, Boons | `--ar 3:2` |
| nat1.png | 1254 x 1254 | Players Reference, beside Natural 1 | `--ar 1:1` |
| rest.png | 1983 x 793 (shown 3.4:1) | Players Reference, Damage and Rest | `--ar 5:2` |
| refbanner.png | 1080 x 240 | Stewards Reference banner | `--ar 4.5:1` |

## Prompts

### cover.png (1229 x 1280 px): Rules cover
```
A squad of four silhouetted figures in a ruined village street at dusk, a rifleman, a medic with a satchel, a radioman with a pack set and a sapper with a coil of wire, bombed-out stone houses and a broken church steeple behind them, searchlights crossing a smoky sky, centered with a white margin. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 1:1 --v 9 --no color, gray wash, text, border, frame
```

### heroes.png (1618 x 971 px): Rules, What Is Brain & Brawn
```
A mixed squad crowded around a table in a farmhouse cellar lit by one hanging bulb, a map, a field radio, dice, tin mugs and a chart of a bridge pinned to the wall, leaning in to plan something dangerous, deep shadows, keep detail off the outer 5 percent. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### portraits.png (1598 x 698 px): Rules, Making a Character
```
A row of four head-and-shoulders portraits in simple box frames: a weary infantry sergeant in a steel helmet, a young nurse in a field cap, a sharp-eyed interpreter in a trench coat, a grinning scout with a camouflage scarf. Each face distinct and expressive. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 3:1 --v 9 --no color, gray wash, text, border, frame
```

### referee.png (1619 x 960 px): Rules, Running the Game
```
A shadowed Steward behind a folding map table covered in battle maps and pinned reconnaissance photos joined with string, only eyes and hands visible, scattered dice, a field telephone and a hooded desk lamp, keep detail off the outer 5 percent. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### fight.png (2176 x 544 (shown 5:1) px): Rules, Combat banner
```
A wide frieze of a street fight in a ruined town: soldiers crouched behind rubble, an overturned cart and a burned truck trading fire with a patrol advancing through smoke, muzzle flashes, flying brick dust, the clash running edge to edge along the middle of the band. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 4:1 --v 9 --no color, gray wash, text, border, frame
```

### loot.png (2172 x 493 px): Rules, Gear and Treasure banner
```
A cellar floor piled with salvage: ammunition crates, cartons of cigarettes, a captured helmet, a radio set, tins of rations, a pistol, a coil of wire and a jeweled necklace spilling from a satchel, with a pair of eyes glinting behind the pile, wide horizontal band. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 4:1 --v 9 --no color, gray wash, text, border, frame
```

### qbanner.png (2176 x 544 (shown 5.5:1) px): Players Reference top banner
```
A wide panoramic silhouette of a bombed European town at night: broken steeple, shattered arches, a water tower, barbed wire along the foreground, searchlight beams and distant aircraft, composed as a wide horizontal band with the skyline along the middle. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 4:1 --v 9 --no color, gray wash, text, border, frame
```

### sketch.png (1300 x 1403 px): Players Reference, Making a Character
```
A full-length soldier standing front-on in a greatcoat and steel helmet with a rucksack and holstered pistol, plus small side studies around the figure like a character sheet: a lantern, a bedroll, a field radio, a hand gripping a pistol and two face studies, on blank white paper. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 1:1 --v 9 --no color, gray wash, text, border, frame
```

### blade.png (1774 x 807 px): Players Reference, On Your Turn
```
A soldier mid-action vaulting a low stone wall with a rifle in one hand and a grenade raised in the other, a foe turning toward them, dust and sparks, dynamic angle, on blank white paper. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 2:1 --v 9 --no color, gray wash, text, border, frame
```

### boons.png (1536 x 1024 px): Players Reference, Boons
```
A battered field radio set, a lucky coin, a signal flare, a compass and a prayer book arranged on an ammunition crate, each glowing faintly with rays of light, a dark cellar behind. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### nat1.png (1254 x 1254 px): Players Reference, beside Natural 1
```
A soldier comically tripping over a coil of wire, helmet flying off, a grenade rolling from a pouch, a startled goat in the background, centered on blank white paper. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 1:1 --v 9 --no color, gray wash, text, border, frame
```

### rest.png (1983 x 793 (shown 3.4:1) px): Players Reference, Damage and Rest
```
A squad resting at dawn in a barn: a medic bandaging a hand, a soldier writing a letter by a lantern, a pot of coffee on a stove, bedrolls on hay, calm and warm, wide horizontal band. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 5:2 --v 9 --no color, gray wash, text, border, frame
```

### refbanner.png (1080 x 240 px): Stewards Reference banner
```
A thin horizontal strip of barbed wire, sandbags and a distant ruined church silhouette, simple and quiet. Style: black and white pen-and-ink engraving in the manner of 1940s wartime illustration, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --ar 4.5:1 --v 9 --no color, gray wash, text, border, frame
```
