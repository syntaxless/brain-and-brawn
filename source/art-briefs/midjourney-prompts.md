# Brain & Brawn: Fantasy Midjourney prompts

Generated Dec 13, 2026 from the Midjourney Create page (every job in your recent history, 104 jobs) and matched to the finished art by image comparison.

## Read this first
- **--sref and --oref are not in the text below.** Midjourney's page shows image references as a thumbnail chip, not as text, so the export has the prompt text, `--ar`, `--v`, `--ow` and `--no` only. The style reference used on every prompt in this project was:
  `--sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png`
  (the Cassian's room image). The saved first-batch file shows it on all 16 core-doc prompts, and the module prompt list used the same URL. I could not see the chip on later jobs, so for those it is believed, not confirmed. The `--v 7 --ow` jobs (Crow and character sheets) also had an `--oref` image I can't read from here.
- **Model:** `--v 9` unless shown (the `--ow` jobs and the Module 2/3 character sheets used `--v 7`, because V9 rejects `--oref`).
- **Aspect ratio:** when no `--ar` appears, the job was square (1:1, Midjourney's default, which it doesn't print).
- **Image numbers:** each job gives four images. "Image 1" is top-left, 2 top-right, 3 bottom-left, 4 bottom-right. File suffixes `_0` to `_3` are the same four images in that order.
- **Final files in Module 1/2/3:** Module slots were generated in several runs of identical prompts. The final file name is right, but when a prompt appears more than once, I can't tell which run produced it. All runs are listed, newest first.
- **GPT images:** Module 1 cover, and the three module maps, are not Midjourney. No prompts for those are here.

## Edits applied after generation
**Core docs (Rules, Players Reference, Steward's Reference)**
1. Pick one of four images, convert to grayscale, resize or crop to the slot size.
2. Cut to 8 gray levels with the lookup table `(i*7+127)//255*255//7`, after `UnsharpMask(radius 1.2, percent 50, threshold 2)`.
3. Slot sizes: cover 1229x1280, heroes 1618x971, portraits strip 1598 wide (four portraits tiled), fight 2176x544 (shown 5:1), loot 2172x493, referee 1619x960, qbanner 2176x544 (shown 5.5:1), nat1 1254x1254, sketch 1400x1400, blade 1774x807, boons 1536x1024, rest 1983x793, refbanner 1080x240.
4. The page crops 4:1 art to 5:1 (combat) and 5.5:1 (ruins) with `object-fit: cover`, about 20% off top and bottom.

**Module art**
1. Grayscale, Lanczos resize to 2250 wide, `UnsharpMask(radius 1.6, percent 70, threshold 2)`.
2. Crop to the slot height (Module 1 heights: 560 to 956, with a vertical bias for the rim, chained chamber and drowned crossing). Module 2/3 banners are 2250x956 (2.35:1) with no crop.
3. Cut to 8 gray levels (same lookup table). Covers are 2250x2250.
4. The Module 2/3 files that match `mj_v2`, `mj_v3`, `mj_v4` and `mj_v5` were swapped in during later rebuilds; the exact conversion script for those swaps was not saved, so the recipe above is the one used for the first pass (`conv.py`) and was reapplied by hand (verify).

**Style line used in almost every prompt:** "Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border."


---

## Core docs: Players Reference

### qbanner.png | Top ruins banner, 5.5:1 slot
**Status:** FINAL: mj_ar4_ruins_0 (image 1, top-left). Native 2176x544, shown at 5.5:1 with object-fit cover.  
**Job id:** `3ae84429-996c-47e4-a325-2d916bc9b9f1`  

```
A wide panoramic skyline strip of ruined towers, broken arches and bare dead trees silhouetted against a pale night sky with a full moon and a few distant birds, composed as a wide horizontal band. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 4:1 --v 9 --no color, gray wash, text, border, frame
```

### sketch.png | "Making a Character" art, step 5 sits under it, square, 2.7 in tall
**Status:** FINAL: mj_fa9_gob_1 (image 2, top-right). Square 1400x1400, 8 gray levels.  
**Job id:** `4981d79e-c602-4d5c-9c2d-fef1189e46f1`  

```
Two cheerful playful goblins giving each other piggyback rides, one goblin riding on the back of the other, both grinning with big pointed ears and sharp toothy smiles, ragged tunics, one waving a little dagger in the air, comical and charming, full figures centered on blank white paper, small ground shadow only, no scenery, no background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame, sky, landscape, background scene
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: Gimli-style dwarf (mj_fa8_dwarf).  
**Job id:** `06e38f4e-ba72-4741-b77d-790cf0e142d8`  

```
Full-length standing fantasy dwarf warrior, short stocky and broad, long braided beard, riveted iron helm, heavy chainmail and layered armor, stern grim expression, round shield on one arm and a battle axe held in the other hand, arms down at his sides, centered figure on blank white paper, small ground shadow only, no scenery, no background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame, sky, landscape, background scene, smile, waving
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: generic adventurer, rejected as "smile and wave" (mj_fa7_adv).  
**Job id:** `f74af8ce-6188-4afc-baa8-ef4b2927074d`  

```
Full-length standing fantasy adventurer, friendly confident hero with a sword at the hip, backpack, bedroll and lantern, travelling cloak, cheerful determined face, one hand raised in greeting, centered figure on blank white paper, small ground shadow only, no scenery, no background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame, sky, landscape, background scene
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: square ranger figure (mj_fa6_crowsq).  
**Job id:** `6a5dc7ec-ef77-4bfd-8dc5-ba4eb60c7888`  

```
Full-length standing figure of a grim marsh-country ranger, heavy patched leather jerkin, coil of rope over one shoulder, quiver at hip, crossbow at belt, weathered stern face, mud-stained boots, centered, square composition, vignette that fades softly into blank white paper, no ground, no sky, no scenery. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame, sky, ground, landscape
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: Crow model-sheet attempts on blank paper (mj_fa4_crowplain / mj_fa5_crowref; the --ow runs used --v 7).  
**Job id:** `b90f4659-9436-4d05-9dbf-66501b7ff134`  

```
A character model sheet drawn on blank white paper: a lean weathered hunter with short dark hair and stubble, leather jerkin, wrist brace, rope coil on his shoulder, canvas pack, holding a hunting bow, full figure standing in the center, with smaller sketches around him: a head study, a hand drawing a bowstring, a quiver of arrows, a coil of rope, a canvas pack and a belt knife. Pure white background, nothing behind the drawings. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:4 --v 9 --no color, gray wash, text, border, frame, background, ground, grass, sky, horizon, scenery, landscape
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: Crow model-sheet attempts on blank paper (mj_fa4_crowplain / mj_fa5_crowref; the --ow runs used --v 7).  
**Job id:** `a2c0ff9d-f32b-4c90-8394-8b05d4d0119b`  

```
A character model sheet drawn on blank white paper: a lean weathered hunter with short dark hair and stubble, leather jerkin, wrist brace, rope coil on his shoulder, canvas pack, holding a hunting bow, shown in three poses side by side (front, three-quarter and back) with nothing else on the page, no sky, no ground, no horizon, no landscape, completely empty white paper around the figures. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:4 --v 7 --ow 100 (character/omni reference weight) --no color, gray wash, text, border, frame, background, ground, grass, sky, horizon, scenery, landscape
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: Crow-style hunter study sheets (mj_fa2_crow / mj_fa3_crow).  
**Job id:** `1efcb1e5-71b3-4d96-89ea-c30437adfb39`  

```
A character study sheet of a lean weathered hunter with short dark hair and stubble, leather jerkin, wrist brace, rope coil on his shoulder and a canvas pack, holding a hunting bow, full figure standing in the center, with smaller sketches around him: a head study, a hand drawing a bowstring, a quiver of arrows, a coil of rope, a canvas pack and a belt knife. Isolated cutout drawing on a pure white background, no ground, no scenery, no backdrop, no shading behind the figures, the edges of the drawing fade out to blank white paper. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:4 --v 7 --ow 300 (character/omni reference weight) --no color, gray wash, text, border, frame, background, ground, scenery, landscape, sky
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: first goblin character sheet (mj_fa_p_goblin).  
**Job id:** `005cd746-4866-4b2f-8c4f-f8fbc8f9f4e2`  

```
A character study sheet of a scrawny goblin scavenger in a ragged long coat and big boots, holding a lantern, full figure standing in the center, with smaller sketches around him: two head studies, a hand holding a dagger, a lantern, a rolled bedroll backpack and a leather satchel. White background, wide composition with the sketches spread out on both sides. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:4 --v 9 --no color, gray wash, text, border, frame
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: Crow-style hunter study sheets (mj_fa2_crow / mj_fa3_crow).  
**Job id:** `4248d70c-924b-4195-a30f-91704fc3808d`  

```
A character study sheet of a lean weathered hunter with short dark hair and stubble, leather jerkin, wrist brace, rope coil on his shoulder and a canvas pack, holding a hunting bow, full figure standing in the center, with smaller sketches around him: a head study, a hand drawing a bowstring, a quiver of arrows, a coil of rope, a canvas pack and a belt knife. White background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:4 --v 7 --ow 300 (character/omni reference weight) --no color, gray wash, text, border, frame
```

### rest.png | "Damage and Rest"
**Status:** FINAL: mj_fa_p_field_3 (image 4, bottom-right). Resized to 1983x793.  
**Job id:** `e03d815e-c1dc-4bef-a6d3-0ae87016cc48`  

```
A bleak wide battlefield of tall grass under a heavy sky: skeletons in rusted armor, broken shields and spears, a tattered banner on a pole in the distance. Low horizon, wide. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:2 --v 9 --no color, gray wash, text, border, frame
```

### boons.png | "Boons"
**Status:** FINAL: mj_fa_p_wand_0 (image 1, top-left). Resized to 1536x1024 slot.  
**Job id:** `e0048f59-13d2-4e4e-a115-20da911b2382`  

```
A still life: a carved magic wand with a glowing crystal tip throwing sparks of lightning, lying on a dark wooden table beside an unrolled scroll, an open grimoire with a triangle sigil, a candle, coins and two dice. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### blade.png | "On Your Turn"
**Status:** FINAL: mj_fa_p_book_1 (image 2, top-right). Resized to 1774x807.  
**Job id:** `d0be9070-f0ed-471d-bb1c-454d60e09a19`  

```
A still life: an open spellbook with a star map, a long sword laid across it, a human skull on the left, a burning candle in a holder on the right, polyhedral dice in front. Plain white background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 11:5 --v 9 --no color, gray wash, text, border, frame
```

### sketch.png (earlier attempt) | "Making a Character" art
**Status:** Not used: first goblin character sheet (mj_fa_p_goblin).  
**Job id:** `00f7e0eb-3417-4258-9092-eeea53d4cadf`  

```
A character study sheet of a scrawny goblin scavenger in a ragged long coat and big boots, holding a lantern, full figure in the center, with smaller sketches around it: two head studies, a hand holding a dagger, a lantern, a rolled bedroll backpack and a leather satchel. White background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 4:5 --v 9 --no color, gray wash, text, border, frame
```

### nat1.png | Beside "Natural 1" (square)
**Status:** FINAL: mj_fa_p_d20_2 (image 3, bottom-left). 1254x1254.  
**Job id:** `e5c8e244-96a4-4613-9947-2e75bf1856bc`  

```
A single black twenty-sided die with white engraved numbers, the number 1 facing up, tumbling across a rough wooden table, motion lines, cast shadow, close view. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame
```

### qbanner.png (old version) | Top ruins banner
**Status:** REPLACED by the 4:1 rerun below (qbanner_old.png).  
**Job id:** `61b3c212-79a0-4ee3-801f-46bd69b24e87`  

```
A wide thin strip silhouette of ruined towers and dead twisted trees under a full moon with a few birds flying, white sky, low horizontal band. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 13:2 --v 9 --no color, gray wash, text, border, frame
```


---

## Core docs: Rules PDF

### fight.png | Combat banner, 5:1 slot
**Status:** FINAL: mj_ar4_battle_2 (image 3, bottom-left). Native 2176x544, shown at 5:1 with object-fit cover (about 20% cropped top and bottom).  
**Job id:** `3c2643de-08b7-4374-87e2-100ad9986987`  

```
A wide panoramic strip of a battlefield after a fight: broken shields, snapped spears and the bodies of fallen warriors and beasts lying across muddy ground under a streaky stormy sky, composed as a wide horizontal band with the action along the middle. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 4:1 --v 9 --no color, gray wash, text, border, frame
```

### referee.png | "Running the Game", Steward behind screen
**Status:** FINAL: mj_fa_r_screen_1 (image 2, top-right). Resized to 1619x960.  
**Job id:** `85a4d4a0-8a77-48ab-9d61-88323106df29`  

```
A hooded figure hides behind a tall three-panel game master screen painted with occult symbols, only his glaring eyes and hands visible. A burning candle, a pile of skulls and scattered polyhedral dice in front. White background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:3 --v 9 --no color, gray wash, text, border, frame
```

### loot.png | "Gear and Treasure" banner
**Status:** FINAL: mj_fa_r_hoard_2 (image 3, bottom-left). Resized to 2172x493.  
**Job id:** `d939fa17-d9d4-43ee-a3d8-44e53283f62a`  

```
A cave mouth full of a dragon's hoard seen as a wide low band: golden goblets, a crown on a skull, heaps of coins, a heavy treasure chest, a lantern, glowing eyes in the dark behind. White background below. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 9:2 --v 9 --no color, gray wash, text, border, frame
```

### fight.png (old version) | Combat banner
**Status:** REPLACED by the 4:1 rerun below (file fight_old.png).  
**Job id:** `480481e7-a5b8-4b98-ae00-1d5290ce7e01`  

```
A very wide thin strip of a battlefield after the fight: broken shields, fallen soldiers, a slain beast, scattered weapons, all in a low horizontal band, white background above. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 7:1 --v 9 --no color, gray wash, text, border, frame
```

### portraits.png | portrait 4 of 4 (madman)
**Status:** FINAL: mj_fa_r_port4_0 (image 1, top-left). The four portraits were tiled into one 1598 px-wide strip.  
**Job id:** `bc7d6415-ed57-483f-bd66-64cd8f86efd5`  

```
Portrait of a wild-eyed ragged old madman with long tangled hair and beard, hand to his forehead, a strange amulet at his chest, head and shoulders, plain white background, tall vertical portrait. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 3:4 --v 9 --no color, gray wash, text, border, frame
```

### portraits.png | portrait 3 of 4 (rogue)
**Status:** FINAL: mj_fa_r_port3_3 (image 4, bottom-right).  
**Job id:** `138b81c0-62a2-45c6-94d0-0fe970d6aedd`  

```
Portrait of a smirking rogue woman in a hood with an earring, holding a dagger up near her face, head and shoulders, plain white background, tall vertical portrait. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 3:4 --v 9 --no color, gray wash, text, border, frame
```

### portraits.png | portrait 2 of 4 (warrior)
**Status:** FINAL: mj_fa_r_port2_3 (image 4, bottom-right).  
**Job id:** `758a697c-8970-44bd-86ef-47640c573e5a`  

```
Portrait of a scarred human warrior in chainmail with a steel pauldron, stern, head and shoulders, plain white background, tall vertical portrait. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 3:4 --v 9 --no color, gray wash, text, border, frame
```

### portraits.png | Section "Making a Character", portrait 1 of 4 (wizard)
**Status:** FINAL: mj_fa_r_port1_0 (image 1, top-left).  
**Job id:** `7e353946-d09c-4b11-a220-5240b279840a`  

```
Portrait of an old bearded wizard in a deep hood and round spectacles holding a closed book, head and shoulders, plain white background, tall vertical portrait. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 3:4 --v 9 --no color, gray wash, text, border, frame
```

### heroes.png | Section "What Is Brain & Brawn?" (tavern scene)
**Status:** FINAL: mj_fa_r_tavern_2 (image 3, bottom-left). Resized to 1618x971.  
**Job id:** `270eb3bc-4e62-4790-b633-b5fa21d32ecd`  

```
Five adventurers crowd around a tavern table studying a treasure map: a huge scarred barbarian in furs, a bearded dwarf with a tankard, a hooded old wizard, a sharp-eyed elf archer and a grizzled knight. A skull, dice, a coin purse and a short sword on the table, candles burning. Tight crop, faces lit by candlelight. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 5:3 --v 9 --no color, gray wash, text, border, frame
```

### cover.png | Cover, large centre panel
**Status:** FINAL: mj_fa_r_cover_1 (image 2, top-right). Reframed/cropped to 1229x1280 (match only 0.56, so heavier crop than other slots).  
**Job id:** `7202b282-ba5f-4acf-a507-d57b767cb382`  

```
A colossal iron-bound dungeon door stands half open in a crumbling stone wall, huge hooded stone figures leaning over it from above. Beyond the door is a black void. In the foreground a small party of adventurers climbs worn steps, one holding a glowing lantern, one carrying a big shield. Open black interior is the focal point. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame
```


---

## Core docs: Steward's Reference

### refbanner.png (earlier attempt) | Banner
**Status:** Not used: mj_fa2_bench (workbench strip).  
**Job id:** `392b215e-6c51-43d3-96e3-994c97de7dd5`  

```
A wide panoramic game master's workbench strip stretching from the left edge to the right edge: a tall folded game master screen in the middle with a hooded head peeking over the top, on both sides stacks of books, skulls, candles, scrolls, dice, a lantern and a map, filling the whole width with no empty white space at the sides. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 9:2 --v 9 --no color, gray wash, text, border, frame
```

### refbanner.png | Top banner, full width, 1080x240
**Status:** FINAL: mj_fa2_vig_1 (image 2, top-right).  
**Job id:** `e90cb1bc-7bc8-4cb2-a1b5-43ca853266be`  

```
A wide panoramic game master's table vignette running edge to edge across the whole frame: in the center a hooded figure standing behind a tall closed game master screen, only the top of his hood and his two hands showing above its edge. To the left a heap of skulls, a burning candle and rolled scrolls; to the right scattered polyhedral dice, a goblet, a dagger and an open book. Objects continue all the way to the left and right edges, no empty white margins. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 9:2 --v 9 --no color, gray wash, text, border, frame, face
```

### refbanner.png (earlier attempt) | Banner
**Status:** Not used: mj_fa_s_screen.  
**Job id:** `d7155620-c84f-4ec9-81c9-8f7f7e5ebb81`  

```
A hooded figure peeks over a closed game master screen, a candle, a skull and rolled scrolls beside him, small wide vignette, white background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 9:2 --v 9 --no color, gray wash, text, border, frame
```


---

## Module 1: The Sunken Sanctum

### the-shrine.png | The shrine
**Status:** Final file mj_m1_the-shrine.png.  
**Job id:** `8c51925c-b2fc-42e4-a559-e85dfa2993a7`  

```
A round stone shrine on a small island, lit with a faint green glow. A stone post in the center holds one small dark iron bell. Around it is a ring of black water with nine coin-sized hollows set around its edge like a clock face. Green glow rendered as a soft white halo. The bell is dark with a thin rim highlight. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-drowned-crossing.png | The drowned crossing
**Status:** Final file mj_m1_the-drowned-crossing.png.  
**Job id:** `fbf5cabe-d27a-4339-82bd-b0fd74bd19e7`  

```
A straight drowned stone causeway running away through misty reeds. Pale swollen drowned figures with open palms rise from the water on both sides of it. At the far end, a ferryman in a long coat and wide-brimmed hat stands waiting. Figures are pale and silent, not gory. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-sunken-chapel.png | The sunken chapel
**Status:** Final file mj_m1_the-sunken-chapel.png.  
**Job id:** `4e4307d2-d458-4ad2-9112-47206d62f19e`  

```
A ruined chapel with a fallen roof. A hooded man sits on a broken pew with a crossbow across his knees and a shuttered lantern at his feet. Moonlight pours through holes in the roof and lights the rubble. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-flooded-hall.png | The flooded hall
**Status:** Final file mj_m1_the-flooded-hall.png.  
**Job id:** `ee55c608-92a5-4def-bd96-9b1037ede212`  

```
A vast flooded stone hall seen from above the water. Round pillars rise from black water, a toppled pillar lies like a ramp, a rotted rope bridge sags between two pillars. Long ripples on the surface hint at something huge and eel-like beneath. A heavy knotted rope hangs down into the hall from the ceiling opening high above, a small dark iron bell tied near its end. The bell is small and dark, only a thin highlight. The rope is thick and plain; keep both modest, not the focus. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-rim.png | The rim (small)
**Status:** Final file mj_m1_the-rim.png.  
**Job id:** `3d6ec202-599e-4ff9-a979-3bd22be848bd`  

```
A leaning stone bell tower rises out of a sinkhole at dusk, a big moon behind it. A knotted rope hangs from a dead tree at the left and drops over the edge into the dark. In the foreground, on a flat stone at the rim, a short stack of old coins sits inside a smudged chalk ring. The bell in the tower is dark iron, silhouetted against the moon. The sinkhole is a black void. Only the moon and sky are bright. Coins dull, not shiny. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### market-street.png | Market street
**Status:** Final file mj_m1_market-street.png.  
**Job id:** `aa0d3135-ce3e-4b6d-9719-36444dcf4644`  

```
A narrow muddy street in a marsh village. A lantern-shaped hanging inn sign (no words), a smithy glowing orange at one side, a general store with ropes and lanterns hanging from its front. A few townsfolk in plain wool stand in the street and glance warily at strangers. Puddles, wet planks, low gray sky. Street runs straight back toward the middle of the frame. Keep it uncluttered: five or six figures at most. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### tollbrook.png | Tollbrook (small)
**Status:** Final file mj_m1_tollbrook.png (single upscaled image).  
**Job id:** `0d9fd7fe-366d-4233-aba9-7d198fc735ee`  

```
A marsh-edge village at dusk. Crooked roofs, a ferry landing on a brown channel, a small chapel on a hill behind. Small iron bells hang on every doorframe. Smoke from a few chimneys, reeds at the water's edge. Wide establishing shot; no large figures in the foreground. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### map-of-the-delve.png | Map of the delve
**Status:** Not used. The published map is a GPT image.  
**Job id:** `cd99e24e-2ec1-486b-9f9c-e23187fada89`  

```
Top-down hand-drawn dungeon map in black ink on white paper, no labels and no text. The sinkhole rim at the left edge in open marsh, no village (Tollbrook is half a day away); a rope descending into a large flooded pillared hall; a short tunnel to a chained chamber; a stair up to a ruined chapel; a long straight causeway across marsh to a round shrine on an island. Old-chart feel, decorative reeds and ripples. Draw it flat, from above. It is a map, not a scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### coin-seal-and-bells.png | Coin, seal and bells
**Status:** Final file mj_m1_coin-seal-and-bells.png.  
**Job id:** `c6c9f312-75ad-4043-9a07-076465509aaf`  

```
Top-down still life on a flat gray stone surface. A small dull brass coin stamped with a bell, beside a brass seal showing three bells in a triangle, and a hand-sized dark iron bell lying on its side. Clean linework, plain surface, even light. Objects spaced out with empty stone between them. Keep the bell dark. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### coin-seal-and-bells.png | Coin, seal and bells
**Status:** Final file mj_m1_coin-seal-and-bells.png.  
**Job id:** `5144ac8e-cc92-452b-9817-5a2a96b5b8f5`  

```
Top-down still life on a flat gray stone surface. A small dull brass coin stamped with a bell, beside a brass seal showing three bells in a triangle, and a hand-sized dark iron bell lying on its side. Clean linework, plain surface, even light. Objects spaced out with empty stone between them. Keep the bell dark. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-shrine.png | The shrine
**Status:** Final file mj_m1_the-shrine.png.  
**Job id:** `2a9a557b-ac81-4c13-87aa-a7f519607122`  

```
A round stone shrine on a small island, lit with a faint green glow. A stone post in the center holds one small dark iron bell. Around it is a ring of black water with nine coin-sized hollows set around its edge like a clock face. Green glow rendered as a soft white halo. The bell is dark with a thin rim highlight. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-drowned-crossing.png | The drowned crossing
**Status:** Final file mj_m1_the-drowned-crossing.png.  
**Job id:** `378999cd-f552-4160-a68d-8503bfab0588`  

```
A straight drowned stone causeway running away through misty reeds. Pale swollen drowned figures with open palms rise from the water on both sides of it. At the far end, a ferryman in a long coat and wide-brimmed hat stands waiting. Figures are pale and silent, not gory. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-sunken-chapel.png | The sunken chapel
**Status:** Final file mj_m1_the-sunken-chapel.png.  
**Job id:** `36b1b3fc-1764-4a5f-aab7-862b6c1634c6`  

```
A ruined chapel with a fallen roof. A hooded man sits on a broken pew with a crossbow across his knees and a shuttered lantern at his feet. Moonlight pours through holes in the roof and lights the rubble. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-chained-chamber.png | The chained chamber
**Status:** Final file mj_cand_m1_chained-chamber_1.png (image 2).  
**Job id:** `f909e564-8022-470e-9380-ce8ea06d47f8`  

```
A low stone chamber. A drowned, broad-shouldered figure wrapped in rusted chain stands waist-deep in black water in the middle. In an alcove behind him a stone chest glows faintly. Iron hooks hang from the ceiling on chains. The chest glow is the only bright point. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-flooded-hall.png | The flooded hall
**Status:** Final file mj_m1_the-flooded-hall.png.  
**Job id:** `3b13c43d-9b72-4772-800d-db71b7b151cf`  

```
A vast flooded stone hall seen from above the water. Round pillars rise from black water, a toppled pillar lies like a ramp, a rotted rope bridge sags between two pillars. Long ripples on the surface hint at something huge and eel-like beneath. A heavy knotted rope hangs down into the hall from the ceiling opening high above, a small dark iron bell tied near its end. The bell is small and dark, only a thin highlight. The rope is thick and plain; keep both modest, not the focus. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-rim.png | The rim (small)
**Status:** Final file mj_m1_the-rim.png.  
**Job id:** `68ad90b8-c5ef-4ac4-a59e-78042b4f968e`  

```
A leaning stone bell tower rises out of a sinkhole at dusk, a big moon behind it. A knotted rope hangs from a dead tree at the left and drops over the edge into the dark. In the foreground, on a flat stone at the rim, a short stack of old coins sits inside a smudged chalk ring. The bell in the tower is dark iron, silhouetted against the moon. The sinkhole is a black void. Only the moon and sky are bright. Coins dull, not shiny. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### market-street.png | Market street
**Status:** Final file mj_m1_market-street.png.  
**Job id:** `c3205670-01de-488b-85e4-ef1742e63426`  

```
A narrow muddy street in a marsh village. A lantern-shaped hanging inn sign (no words), a smithy glowing orange at one side, a general store with ropes and lanterns hanging from its front. A few townsfolk in plain wool stand in the street and glance warily at strangers. Puddles, wet planks, low gray sky. Street runs straight back toward the middle of the frame. Keep it uncluttered: five or six figures at most. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### tollbrook.png | Tollbrook (small)
**Status:** Final file mj_m1_tollbrook.png (single upscaled image).  
**Job id:** `2f54e708-5df9-44a8-9f2f-625881f40b6f`  

```
A marsh-edge village at dusk. Crooked roofs, a ferry landing on a brown channel, a small chapel on a hill behind. Small iron bells hang on every doorframe. Smoke from a few chimneys, reeds at the water's edge. Wide establishing shot; no large figures in the foreground. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### map-of-the-delve.png | Map of the delve
**Status:** Not used. The published map is a GPT image.  
**Job id:** `1f719045-8eae-4110-bd15-48a4ea81c18e`  

```
Top-down hand-drawn dungeon map in black ink on white paper, no labels and no text. The sinkhole rim at the left edge in open marsh, no village (Tollbrook is half a day away); a rope descending into a large flooded pillared hall; a short tunnel to a chained chamber; a stair up to a ruined chapel; a long straight causeway across marsh to a round shrine on an island. Old-chart feel, decorative reeds and ripples. Draw it flat, from above. It is a map, not a scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### cover.png | Cover
**Status:** Not used. The published cover is the earlier GPT-era image (no Midjourney match).  
**Job id:** `74c558b2-b248-4483-bf59-d87598e578a0`  

```
A leaning stone bell tower rises out of a huge sinkhole at night, a full moon behind it. The bell inside the tower is dark iron, silhouetted against the moon. A thick knotted rope hangs from a dead, twisted tree at the left and drops over the edge into the black void. In the foreground, on a flat cracked stone at the rim, a short stack of old coins sits inside a smudged chalk ring. Torn clouds across the sky. Moon and sky are the bright areas; the sinkhole is a solid black void. Coins dull, not shiny. Keep the top fifth fairly open for a title. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame
```


---

## Module 2: A Ferryman's Fare

### cover.png | Cover (new ferryman, silhouette against the moon)
**Status:** FINAL: mj_m2cov3_1 (image 2, top-right). Upscaled to 2250, 8 gray levels.  
**Job id:** `4df6f4c1-3188-4a85-ae60-1b1d4fbc272d`  

```
A tall drowned ferryman in a sodden long coat and wide-brimmed hat, face hidden in shadow, standing facing the viewer on a flat-stone marsh causeway, one arm raised high holding a glowing brass lantern aloft, the other arm hanging straight down at his side, empty hand relaxed, nothing in that hand, seen in full dark silhouette against an enormous full moon filling the sky behind him, ominous heavy storm clouds engraved in dense crosshatching swirling around the moon, black still water and reeds on both sides, night. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame, bells, coin, two raised arms, outstretched hand
```

### cover.png | Cover (new ferryman, silhouette against the moon)
**Status:** Run mj_m2cov2: not used.  
**Job id:** `23f970e0-a5ce-49ad-8664-96cb41dc1fbc`  

```
A tall drowned ferryman in a sodden long coat and wide-brimmed hat, face hidden in shadow, standing still and facing the viewer on a flat-stone marsh causeway, one arm hanging down at his side and the other holding a lit brass lantern low at his hip, nothing else in his hands, no raised arms, seen in full dark silhouette against an enormous full moon filling the sky behind him, ominous heavy storm clouds engraved in dense crosshatching swirling around the moon, black still water and reeds on both sides, night. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame, bells, coin, raised arm, outstretched hand
```

### cover.png | Cover (new ferryman, silhouette against the moon)
**Status:** Run mj_m2cov (lantern held aloft): not used.  
**Job id:** `63cad268-0609-477a-94ad-5645b66adb53`  

```
A tall drowned ferryman in a sodden long coat and wide-brimmed hat, face hidden in shadow, holds up a glowing brass lantern in one raised hand and offers a single coin in the other open palm, standing on a flat-stone marsh causeway through still black water and reeds, seen in full silhouette against an enormous full moon low on the horizon, ominous heavy storm clouds engraved in dense crosshatching swirling around the moon, dark brooding sky, small bells hanging in the mist. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame
```

### the-foundry.png | The foundry
**Status:** Final file mj_v5_foundry_1.png (image 2).  
**Job id:** `9524addb-18b7-4623-b46c-bec8bfaf7ff7`  

```
A night bell foundry. A glowing crucible of molten metal throws light across the room. In the foreground a thin gentleman in his fifties with graying hair, a long gray coat and round silver spectacles stands watching closely with his hands behind his back. Behind him a founder swaps one small bell for another on a rack. Soot, tongs, molds, heavy timber beams. The crucible glow is the brightest area. Keep the faces calm; this is a quiet, watchful scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --ow 400 (character/omni reference weight) --no color, gray wash, text, border, frame, beard
```

### the-foundry.png | The foundry
**Status:** Final file mj_v5_foundry_1.png (image 2).  
**Job id:** `3191c09d-4f95-4163-9569-7ec54bdf9c56`  

```
A night bell foundry. A glowing crucible of molten metal throws light across the room. In the foreground a gentleman in a long gray coat and round silver spectacles stands watching closely with his hands behind his back. Behind him a founder swaps one small bell for another on a rack. Soot, tongs, molds, heavy timber beams. The crucible glow is the brightest area. Keep the faces calm; this is a quiet, watchful scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### tollbrook-tavern.png | Tollbrook tavern
**Status:** Final file mj_v4_tavern_3.png (image 4).  
**Job id:** `0979bf0e-64e7-4086-ad61-827edede232c`  

```
A smoky marsh tavern with low beams and a dim hearth. In the foreground a nervous young man holds up a wet coin stamped with a bell between two fingers. Wet bootprints cross the plank floor behind him. A few townsmen at tables glance over with suspicion. Small iron bells hang from the doorframe. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### the-crossing-bells.png | The crossing bells
**Status:** Final file mj_v3_m2_crossing-bells_0.png (image 1).  
**Job id:** `d36605bc-a4d6-409a-b6fb-b43b180d9c34`  

```
Three small dark iron bells sit side by side on a flat stone at the edge of still marsh water. Behind them, the drowned ferryman in his sodden wide-brimmed hat rises from the reeds waist-deep in the water, face in shadow, one pale hand held out toward the bells. Mist behind him, a few ripple rings in the black water. Bells dark iron with only a thin rim highlight. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### the-crossing-bells.png | The crossing bells
**Status:** Final file mj_v3_m2_crossing-bells_0.png (image 1).  
**Job id:** `0d1dffe1-2935-4331-9d03-d826dee85692`  

```
Three small dark iron bells sit side by side on a flat stone at the edge of still marsh water. Behind them, a drowned ferryman in a sodden wide-brimmed hat rises from the reeds, one pale hand held out toward the bells. Mist behind him, a few ripple rings in the black water. Bells dark iron with only a thin rim highlight; the ferryman matches the cover. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-foundry.png | The foundry
**Status:** Final file mj_v5_foundry_1.png (image 2).  
**Job id:** `31675e64-a6db-4dd0-b0b7-9ade94587415`  

```
A night bell foundry. A glowing crucible of molten metal throws light across the room. In the foreground a man in a gray coat and round silver spectacles stands watching closely with his hands behind his back. Behind him a founder swaps one small bell for another on a rack. Soot, tongs, molds, heavy timber beams. The crucible glow is the brightest area. Keep the faces calm; this is a quiet, watchful scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### eel-stair.png | Eel Stair
**Status:** Final file mj_v2_m2_eel-stair_1.png (image 2).  
**Job id:** `94069049-6f4b-4a8a-ab3a-859fbbe4071c`  

```
Steep stone steps climbing between leaning river-town houses. Halfway up, a single blue door (render it as a plain dark door with a heavy bar). A lean guard with a drawn blade stands beside it, watching down the stair. One upper window overhangs the water on the left. Wet stones, drip lines, narrow slice of night sky. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-shepherd-hut.png | The shepherd hut
**Status:** Final file mj_v2_m2_shepherd-hut_2.png (image 3).  
**Job id:** `0c90200b-b1a6-4d6e-8086-68e169a74b42`  

```
A ruined shepherd hut with half a roof, standing above a river ford at night. A thin snare line is strung through the tall grass in the foreground. Far across the black water, a single distant green lantern glows in the mist. A low moon behind cloud. The green lantern is the only lit point; render it as a small bright spot with a few rays, everything else dark. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### tollbrook-tavern.png | Tollbrook tavern
**Status:** Final file mj_v4_tavern_3.png (image 4).  
**Job id:** `e2819cc1-0412-4d53-a77e-b4d2494376db`  

```
A smoky marsh tavern with low beams and a dim hearth. In the foreground a nervous young man holds up a wet coin stamped with a bell between two fingers. Wet bootprints cross the plank floor behind him. A few townsmen at tables glance over with suspicion. Small iron bells hang from the doorframe. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-crossing-bells.png | The crossing bells
**Status:** Final file mj_v3_m2_crossing-bells_0.png (image 1).  
**Job id:** `2dba3298-fd04-41ee-bfa9-1d94d3983296`  

```
Three small dark iron bells sit side by side on a flat stone at the edge of still marsh water. Behind them, a drowned ferryman in a sodden wide-brimmed hat rises from the reeds, one pale hand held out toward the bells. Mist behind him, a few ripple rings in the black water. Bells dark iron with only a thin rim highlight; the ferryman matches the cover. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-foundry.png | The foundry
**Status:** Final file mj_v5_foundry_1.png (image 2).  
**Job id:** `c4031121-a629-46fc-aa25-72526984c4d5`  

```
A night bell foundry. A glowing crucible of molten metal throws light across the room. In the foreground a man in a gray coat and round silver spectacles stands watching closely with his hands behind his back. Behind him a founder swaps one small bell for another on a rack. Soot, tongs, molds, heavy timber beams. The crucible glow is the brightest area. Keep the faces calm; this is a quiet, watchful scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### eel-stair.png | Eel Stair
**Status:** Final file mj_v2_m2_eel-stair_1.png (image 2).  
**Job id:** `a660c59b-e7ea-4b6a-bafa-056b569885a2`  

```
Steep stone steps climbing between leaning river-town houses. Halfway up, a single blue door (render it as a plain dark door with a heavy bar). A lean guard with a drawn blade stands beside it, watching down the stair. One upper window overhangs the water on the left. Wet stones, drip lines, narrow slice of night sky. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-shepherd-hut.png | The shepherd hut
**Status:** Final file mj_v2_m2_shepherd-hut_2.png (image 3).  
**Job id:** `7527b3a7-d885-413b-9fdb-64f331a5da89`  

```
A ruined shepherd hut with half a roof, standing above a river ford at night. A thin snare line is strung through the tall grass in the foreground. Far across the black water, a single distant green lantern glows in the mist. A low moon behind cloud. The green lantern is the only lit point; render it as a small bright spot with a few rays, everything else dark. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### tollbrook-tavern.png | Tollbrook tavern
**Status:** Final file mj_v4_tavern_3.png (image 4).  
**Job id:** `09d96887-a48b-4241-91f3-6bb6efc6677f`  

```
A smoky marsh tavern with low beams and a dim hearth. In the foreground a nervous young man holds up a wet coin stamped with a bell between two fingers. Wet bootprints cross the plank floor behind him. A few townsmen at tables glance over with suspicion. Small iron bells hang from the doorframe. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### map-of-the-road.png | Map of the road
**Status:** Not used. The published map is a GPT image.  
**Job id:** `c06c767e-e80f-4660-b9c4-c219b4706f08`  

```
Top-down hand-drawn map in black ink on white paper, no labels and no text. At the left a marsh village of a few small roofs; a cart road and a river run across to a river town at the right; in the middle a ford with a tiny shepherd hut beside it; and a long causeway leading out to a shrine on an island. Decorative reeds and water ripples, an old-chart feel. Draw it as a map, not a scene: flat, from above. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### cover.png | Cover (first version)
**Status:** Replaced by the three covers below.  
**Job id:** `ef30d1f5-3005-4142-8e2d-2b3d8065fe86`  

```
A single tall hooded ferryman stands alone at the center of a narrow flooded stone causeway, seen from the front, full figure from hat to boots. Sodden wide-brimmed hat shadowing his face, long wet dripping coat. One arm raised holding a lit iron lantern, the other held out low with one small coin in the open palm. Arms close to his body, clean tall silhouette. The causeway runs straight back to a low horizon of reeds and flat water. Pale nearly empty sky with a low moon behind his head. Black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, fine linework like an old fantasy rulebook illustration, no text (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame
```


---

## Module 3: By Lamp Light

### harrow-s-study.png | Harrow's study
**Status:** Final file mj_v5_study_0.png (image 1).  
**Job id:** `760971d2-cc3b-4d8b-8d6c-6275fb837776`  

```
A cramped study with a heavy desk and a lit lamp. A polite thin gentleman in his fifties with graying hair, a long gray coat and round silver spectacles slides a small purse across the desk toward the viewer. Behind him an open drawer is full of tied papers. Shelves of ledgers, a narrow window with rain. Face calm and pleasant. The purse and the tied papers are the focal points. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --ow 400 (character/omni reference weight) --no color, gray wash, text, border, frame
```

### the-lamp-at-the-landing.png | The lamp at the landing
**Status:** Final file mj_v4_landing_3.png (image 4).  
**Job id:** `3c9c055b-04df-4bd9-bff2-c5620ed99562`  

```
An old river landing at dusk. A lean hunter with trembling hands, a coil of rope over one shoulder and a canvas pack, hangs a lit lamp on a post at the end of the landing. Out in the shallows a pale woman in a sodden dark dress wades slowly toward a small figure coming to meet her through the mist. The lamp is the brightest point. Keep the small figure far off, in the mist. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### the-night-boat.png | The night boat
**Status:** Final file mj_m3_the-night-boat.png.  
**Job id:** `c1863652-d9e1-4dd0-b2f5-3bb7d0a60746`  

```
A flat boat slides across a black mill pond with no light on board. A frightened boy stands in the stern poling. A gentleman in a long gray coat sits hunched in the middle. Under the surface beside the boat, a pale shape just visible in the water. No lamp on the boat. Only the pale shape under the water and the faint ripple line are light. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### cassian-s-room.png | Cassian's room
**Status:** Final file mj_v4_cassian_2.png (image 3).  
**Job id:** `9b1d005e-2362-49d9-92a7-f4c00c9f8e90`  

```
A tiny stone room. An old bald brother in a plain gray-hide robe with a rope belt sits at a small table with a gray-hide book open in front of him. Beside him an iron stove has its door open and firelight spills across the floor and his hands. A narrow cot and one shelf behind. The firelight from the stove is the only bright area. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### harrow-s-study.png | Harrow's study
**Status:** Final file mj_v5_study_0.png (image 1).  
**Job id:** `7956c49a-8825-4694-9ec4-62037484b3d4`  

```
A cramped study with a heavy desk and a lit lamp. A polite gentleman in a long gray coat and round silver spectacles slides a small purse across the desk toward the viewer. Behind him an open drawer is full of tied papers. Shelves of ledgers, a narrow window with rain. Face calm and pleasant. The purse and the tied papers are the focal points. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### harrow-s-study.png | Harrow's study
**Status:** Final file mj_v5_study_0.png (image 1).  
**Job id:** `52379821-1fd7-4447-9aea-a5f5f343bbc1`  

```
A cramped study seen straight on from across a heavy desk, a lit lamp at one side. A composed, upright, polite man in a gray coat and round silver spectacles sits centered behind the desk with his hands calmly folded, a faint pleasant smile, relaxed and tidy. A small closed purse rests on the near edge of the desk, pushed toward the viewer. Behind him an open drawer is full of tied papers. Shelves of ledgers, a narrow window with rain. The purse and the tied papers are the focal points. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame, grimace, skull face
```

### the-night-boat.png | The night boat
**Status:** Final file mj_m3_the-night-boat.png.  
**Job id:** `864dea68-993a-47e4-b005-e865afead795`  

```
A flat boat slides across a black mill pond with no light on board. A frightened boy stands in the stern poling. A man in a gray coat sits hunched in the middle. Under the surface beside the boat, a pale shape just visible in the water. No lamp on the boat. Only the pale shape under the water and the faint ripple line are light. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-barred-blue-door.png | The barred blue door
**Status:** Final file mj_m3_the-barred-blue-door.png.  
**Job id:** `305d98e3-57fe-4ba6-9e4a-87b529c4ec8f`  

```
A town doorway at night, a dark door with a heavy iron bar across it, rendered as plain dark wood. A hired crossbowman at an upper window aims down at the street. A young face peers through shuttered slats. In the foreground a hero's hand holds up a glowing lamp. The hand with the lamp is in the foreground, partly cropped, with the lamp as the brightest point. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-drowned-mill.png | The drowned mill
**Status:** Final file mj_m3_the-drowned-mill.png.  
**Job id:** `ba1c315a-e42a-4f88-87a7-d3f7459960ad`  

```
A half-sunk water mill at the edge of a pond. A huge mossy wheel, a wooden sluice gate and a brake lever in the foreground. On the far bank a silent woman kneels and washes cloth at the water's edge. Drizzle, low mist. Keep the woman small and far away. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### harrow-s-study.png | Harrow's study
**Status:** Final file mj_v5_study_0.png (image 1).  
**Job id:** `946baf5c-f327-4810-8922-cac50d3e1989`  

```
A cramped study with a heavy desk and a lit lamp. A polite man in a gray coat and round silver spectacles slides a small purse across the desk toward the viewer. Behind him an open drawer is full of tied papers. Shelves of ledgers, a narrow window with rain. Face calm and pleasant. The purse and the tied papers are the focal points. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### map-of-the-lower-river.png | Map of the lower river
**Status:** Not used. The published map is a GPT image.  
**Job id:** `7dbb6ede-ec7f-4180-867f-1b04ba6c42c7`  

```
Top-down hand-drawn map in black ink on white paper, no labels and no text. A river town at one end, a marsh village at the other, and between them a ruined water mill with a pond on the lower river. Roads, reeds, small bridges, old-chart feel. Flat, from above. A map, not a scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### sallis-on-the-road.png | Sallis on the road
**Status:** Final file mj_m3_sallis-on-the-road.png.  
**Job id:** `5a717c6b-1806-4531-b304-50b8b6bc223e`  

```
Three men walk single file toward the viewer along a raised stone marsh track in the rain at night, all facing forward and all moving the same direction, with a ruined arch, a bare tree and a low moon behind them. In front, a broad bearded man in a heavy fur-collared coat with a bow and quiver on his back. Beside and slightly behind him, a man in a wide-brimmed hat and long dark coat with a sheathed sword. A pace behind, a lean man in a plain long coat, bare-headed, face visible and looking forward like the others. Heavy rain, ripples in the flooded fields, reeds in the foreground. All three are men. Keep them clearly different from each other in hat, coat and build. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame, anyone walking away
```

### the-lamp-at-the-landing.png | The lamp at the landing
**Status:** Final file mj_v4_landing_3.png (image 4).  
**Job id:** `61a27593-c9f4-4c41-8636-f6c19a36e7d4`  

```
An old river landing at dusk. A hunter with trembling hands hangs a lit lamp on a post at the end of the landing. Out in the shallows a pale woman in a sodden dark dress wades slowly toward a small figure coming to meet her through the mist. The lamp is the brightest point. Keep the small figure far off, in the mist. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-lamp-at-the-landing.png | The lamp at the landing
**Status:** Final file mj_v4_landing_3.png (image 4).  
**Job id:** `dac12c76-0f2c-4bfb-9f2e-dd882f49fca0`  

```
An old river landing at dusk. A hunter with trembling hands hangs a lit lamp on a post at the end of the landing. Out in the shallows a pale woman in a sodden dark dress wades slowly toward a small figure coming to meet her through the mist. The lamp is the brightest point. Keep the small figure far off, in the mist. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-night-boat.png | The night boat
**Status:** Final file mj_m3_the-night-boat.png.  
**Job id:** `f675e451-2e6e-40af-b7ed-84db0afe9ead`  

```
A flat boat slides across a black mill pond with no light on board. A frightened boy stands in the stern poling. A man in a gray coat sits hunched in the middle. Under the surface beside the boat, a pale shape just visible in the water. No lamp on the boat. Only the pale shape under the water and the faint ripple line are light. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-barred-blue-door.png | The barred blue door
**Status:** Final file mj_m3_the-barred-blue-door.png.  
**Job id:** `dfd910c9-93bf-40a6-92b6-07ac4d835afd`  

```
A town doorway at night, a dark door with a heavy iron bar across it (render it as plain dark wood). A hired crossbowman at an upper window aims down at the street. A young face peers through shuttered slats. In the foreground a hero's hand holds up a glowing lamp. The hand with the lamp is in the foreground, partly cropped, with the lamp as the brightest point. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-drowned-mill.png | The drowned mill
**Status:** Final file mj_m3_the-drowned-mill.png.  
**Job id:** `b55decf0-d238-45d2-b14a-6cfba645871f`  

```
A half-sunk water mill at the edge of a pond. A huge mossy wheel, a wooden sluice gate and a brake lever in the foreground. On the far bank a silent woman kneels and washes cloth at the water's edge. Drizzle, low mist. Keep the woman small and far away. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### cassian-s-room.png | Cassian's room
**Status:** Final file mj_v4_cassian_2.png (image 3).  
**Job id:** `46e31c12-84ed-42b5-bee8-4159dc0f86bb`  

```
A tiny stone room. An old brother in a plain gray robe sits at a small table with a gray-hide book open in front of him. Beside him an iron stove has its door open and firelight spills across the floor and his hands. A narrow cot and one shelf behind. The firelight from the stove is the only bright area. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### harrow-s-study.png | Harrow's study
**Status:** Final file mj_v5_study_0.png (image 1).  
**Job id:** `1e4d1587-39ec-4961-a3c5-20fb3af1d2c5`  

```
A cramped study with a heavy desk and a lit lamp. A polite man in a gray coat and round silver spectacles slides a small purse across the desk toward the viewer. Behind him an open drawer is full of tied papers. Shelves of ledgers, a narrow window with rain. Face calm and pleasant. The purse and the tied papers are the focal points. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### map-of-the-lower-river.png | Map of the lower river
**Status:** Not used. The published map is a GPT image.  
**Job id:** `91f4ee10-34a4-40ba-80d4-916d2b5c8bb4`  

```
Top-down hand-drawn map in black ink on white paper, no labels and no text. A river town at one end, a marsh village at the other, and between them a ruined water mill with a pond on the lower river. Roads, reeds, small bridges, old-chart feel. Flat, from above. A map, not a scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### sallis-on-the-road.png | Sallis on the road
**Status:** Final file mj_m3_sallis-on-the-road.png.  
**Job id:** `d2dca98c-28d6-40d7-8c7b-e197ce55edd9`  

```
Three men walk single file along a raised stone marsh track in the rain at night, away from a ruined arch and a bare tree on the right and a low moon. In front, a broad bearded man in a heavy fur-collared coat with a bow and quiver on his back. Beside and slightly behind him, a man in a wide-brimmed hat and long dark coat with a sheathed sword. A pace behind, a lean man in a plain long coat with his head turned away. Heavy rain, ripples in the flooded fields, reeds in the foreground. All three are men, clearly different from each other in hat, coat and build. Black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### cover.png | Cover, Annet
**Status:** Final file mj_m3_cover.png.  
**Job id:** `09d118b1-a128-40bf-ba81-857f86644993`  

```
A pale woman in a sodden dark dress and shawl, long wet hair, stands alone in the middle of a flat black marsh pool at dusk, seen from the front at eye level, full figure to the knees in water. She holds a small iron-framed lantern low in front of her with a steady flame; its light is the brightest thing in the image and rays out across the water. Reeds on both sides, a faint line of low hills and one distant roof. Drizzle, mist, ripple rings around her. Sad and still, not monstrous. Keep her silhouette clean and centered. Black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border (no --ar = square 1:1 default) --v 9 --no color, gray wash, text, border, frame
```


---

## Character reference sheets (Worm, Crow and NPCs; not placed in any PDF)

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `767e4304-eedd-4fa4-9da1-be694d2a4595`  

```
Character turnaround model sheet of the same lean man in his thirties, a hired enforcer: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, bare head with short cropped hair, no hat, no hood, no mask, lean hard clean-shaven face clearly visible, identical plain dark coat, a sheathed blade at the hip, neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background, hat, hood, mask, beak
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `afc4d5f0-c1a6-4bf3-b416-7d18a4ec21bb`  

```
Character turnaround model sheet of the same lean enforcer: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, identical bare head, lean hard face, identical dark coat, a sheathed blade at the hip, neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `ad3098c6-e12b-41c4-898f-6569f3c699d1`  

```
Character turnaround model sheet of the same old gray-robed brother: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, identical bald head and lined face, identical gray-hide robe with a rope belt, neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `f597e800-b97a-459d-a64c-76d0a509a35e`  

```
Character turnaround model sheet of the same gentleman: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, identical face, identical long gray coat, round silver spectacles, waistcoat and cane, calm and precise, neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `9b338d49-31ac-49ec-9ec9-476021d66128`  

```
Character turnaround model sheet of the same young man, a nervous tavern runner: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, identical face, identical plain worn shirt, waistcoat and boots, neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `39f46e56-2fd1-406c-907b-8806af4e2e9a`  

```
Character turnaround model sheet of the same drowned ferryman: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, identical sodden wide-brimmed hat shadowing the face, identical long wet ragged coat dripping water, one hand holding a lit lantern, neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `c0666610-0b3a-4994-a011-576c1add8af8`  

```
Character turnaround model sheet of the same gambler: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, identical costume, identical face, identical gear (long coat and waistcoat, cravat, short sword, dagger, small dark lantern at the belt), neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `4214cc2d-e559-4c68-82c1-a4462a5004f5`  

```
Character turnaround model sheet of the same marsh hunter: four full-body views in a row on a plain white background, front view, three-quarter view, side profile and back view, identical costume, identical face, identical gear (rope coil, canvas pack, hunting bow, quiver, belt knife, wrist brace), neutral standing pose, evenly spaced, no scene. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 16:9 --v 7 --no color, gray wash, text, labels, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `1214dac7-cc7d-48ed-881d-4a0e2b8f1238`  

```
Character design: a slim, quick-witted gambler and talker standing in a relaxed neutral pose, full body from head to boots, seen straight from the front, plain white background, no scene. Late twenties, sharp clever face, easy half-smile, tousled hair. Slightly shabby fine clothes: a long waistcoat and coat with a high collar, a loose cravat, a short sword and a dagger at his belt, a small dark lantern hanging from the belt, a few coins in one hand. His left hand is kept gloved and half-hidden. Charming and a little rakish, not heroic. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 2:3 --v 9 --no color, gray wash, text, border, frame, scene, background
```

### character turnaround/design sheet
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `93aac647-9155-4eed-8f6b-9942d8a54e0d`  

```
Character design: a lean, weathered marsh hunter standing in a relaxed neutral pose, full body from head to boots, seen straight from the front, plain white background, no scene. Mid-thirties, short dark hair, stubbled jaw, quiet watchful eyes. Patched leather jerkin over a rough wool shirt, a leather brace on one wrist, a coil of rope over one shoulder, a worn canvas pack on his back, a short hunting bow in one hand, a quiver of arrows at his hip, a belt knife, wet muddy boots. Practical, plain and tired, not heroic. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 2:3 --v 9 --no color, gray wash, text, border, frame, scene, background
```


---

## Other scenes (not placed in any PDF)

### scene
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `80e8c088-5478-4737-97c0-2794a5c30e9d`  

```
The gambler stands in a candlelit toll-house room holding a signet ring up to the firelight with a sly half-smile while a gray-coated man with round spectacles watches him across the table. Papers, a lamp, heavy shadows. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```

### scene
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `ee622893-e4c3-49c1-b941-81db9338651e`  

```
The hunter crouches in tall wet reeds at the edge of a night river ford, bow in hand, one arrow nocked, watching the dark water. A ruined shepherd hut stands behind him and a single far lantern glows across the water. Low moon behind cloud. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 7 --no color, gray wash, text, border, frame
```


---

## Map experiments (not used)

### plan-view map test
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `c17f3db6-1524-4915-8e6b-1c679b0efebf`  

```
A flat orthographic plan-view map drawn straight down from directly above, like a surveyor's chart in black ink on white parchment. No perspective, no horizon, no depth, no 3D shading, no scenery. Labels none. Layout: a river town of tiny roof outlines at one end and a small marsh village at the other end, a winding river between them, and in the middle on the lower river a ruined water mill drawn as a small plan with a round pond beside it. Roads as double lines, reeds as small tick marks, small bridges, old-chart feel. Pen-and-ink woodcut engraving linework, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame, perspective, 3D, landscape, hills, horizon, isometric, scene
```

### plan-view map test
**Status:** Not placed in a book. Kept for reference.  
**Job id:** `943be6e0-aadd-40bf-a1c5-f8c77c723a04`  

```
A flat orthographic plan-view map drawn straight down from directly above, like a surveyor's chart in black ink on white parchment. No perspective, no horizon, no depth, no 3D shading, no scenery. Labels none. Layout left to right: a small village of tiny roof outlines at the left edge; a round pit with a rope descending into a large flooded hall shown as a floor plan with a grid of round pillar circles; a short straight tunnel to a small chained chamber drawn as a plain rectangle; a stair drawn as parallel lines leading up to a ruined chapel drawn as a broken rectangle; a long straight causeway across marsh to a round island with a circular shrine. Old-chart feel with decorative reeds, water ripples and hatched walls. Pen-and-ink woodcut engraving linework, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame, perspective, 3D, landscape, cutaway, horizon, isometric, scene
```

---

## Optional inline images for the Module 2 and 3 second pages (not yet generated)

Added Dec 13, 2026 when Modules 2 and 3 were regrouped by beat. Only the first page of a beat has a banner; the second pages have room for one small inline image each. None are required: the pages build without them. To add one, put `[[ART|<label>|<short description>|sm]]` in the page's markdown (`sm` = 78% width) and save the processed PNG as `art/<label as slug>.png`. Add `--sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png` and generate at `--ar 47:20 --v 9` (or 3:2 for a spot), then process as in "Module art" above.

| Label | Goes on | Page |
| --- | --- | --- |
| The barge at night | Module 2, The Cressford Road: Night on the Water | after the Read aloud box |
| The foundry in chaos | Module 2, Melt Night: The Run | after the Read aloud box |
| Under the wheel | Module 3, The Drowned Mill: Under the Wheel | after the Read aloud box |
| The crossbowman at the window | Module 3, Eel Stair: The Papers Inside | after the Read aloud box |
| Annet in the pond | Module 3, The Mill Pond: Annet's Price | after the Read aloud box (the page is half empty) |

### the-barge-at-night.png | The barge at night
```
A flat river barge poles through black water between reed banks at night, a lantern at the bow. Just off the stern, a tall drowned figure in a sodden wide-brimmed hat rises from the water to the chest, one pale hand resting on the rail. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### the-foundry-in-chaos.png | The foundry in chaos
```
A night foundry in uproar: a knocked crucible spills white-hot metal across a stone floor, sparks and steam, a hero in silhouette leaping the spill with a small bundle of bells under one arm, a lean swordsman filling the doorway behind. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### under-the-wheel.png | Under the wheel
```
A hero swimming under the huge mossy paddles of a half-sunk mill wheel, one hand reaching toward a small bright lamp wedged in the timbers below, water streaming off the slats, a sluice gate dark in the background. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### the-crossbowman-at-the-window.png | The crossbowman at the window
```
The front of a narrow river-town house at night, a hired crossbowman leaning from an upper window with his bow levelled, a barred blue door below, a hero pressed against the wall in the shadow of the stair. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

### annet-in-the-pond.png | Annet in the pond
```
A pale woman in a sodden dark dress stands waist-deep in a black mill pond at night, her face lifted toward a small lit lamp held out by a trembling hand at the edge of the frame. Still water, a few ripple rings, mist. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 3:2 --v 9 --no color, gray wash, text, border, frame
```

## Tollbrook Gazetteer (Dec 14, 2026)

### tollbrook.png | Gazetteer banner (full page width, 2250x956)
**Status:** Final file v9_0 (image 1 of 4), upscaled to 2250x956, unsharp + 8 gray levels. Used only in `fantasy-tollbrook-gazetteer/art/`; Module 1 keeps its own `tollbrook.png`.
**Job id:** `2e8ddec5-9d1f-40f6-9d68-774acb0226fd`

```
A marsh-edge village at dusk. Crooked steep-roofed houses crowd a brown channel with a ferry landing and a moored barge. A small chapel stands on a wooded hill behind, the whole chapel and steeple fully in frame with a wide band of clear sky above it. Small iron bells hang on every doorframe. Smoke from a few chimneys, reeds at the water's edge. Wide establishing shot; no large figures in the foreground. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png --no color, gray wash, text, border, frame
```
(A first try with `--v 7 --iref` of the old banner came out coarse; V9 without a reference was better.)


## Module 4: Flood Night (generated Dec 13, 2026)
Add `--sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png` to each. Save under `source/modules/fantasy-4-flood-night/art/` as the file name shown, then process as for Modules 2/3 and do all swaps in one rebuild.

### cover.png | Cover (1:1)
**Status:** generated; final pick noted in the PR.

```
A huge bronze sluice gate stuck half open in a stone weir at night, black river water pouring through, a lone figure with a lantern on the weir top, rain slanting across the sky. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 1:1 --v 9 --no color, gray wash, text, border, frame
```

### map-of-the-weir.png | Map of the weir
**Status:** generated; final pick noted in the PR.

```
Top-down hand-drawn map: a stone weir with a bronze gate across a river, a ferry cable and landing below it, a low road along the bank with a forge, an inn and a tavern with cellars, marsh beyond. No labels. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-new-gate.png | The new gate
**Status:** generated; final pick noted in the PR.

```
A huge new bronze sluice gate wedged a hand's width from shut between stone piers at night, black river water roaring through the gap, a frightened thin man in a leather apron with a lantern at the winch. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### kit-s-ferry.png | Kit's ferry
**Status:** generated; final pick noted in the PR.

```
A flat ferry torn from its cable swinging out into a black flooded river, a small boy clinging to the rail, a rope trailing, a stone weir looming below. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### hild-s-forge.png | Hild's forge
**Status:** generated; final pick noted in the PR.

```
A smithy at the edge of a flooded road, floodwater curling around the open door, a broad burn-scarred woman at the anvil gripping a hammer, a screw jack and heavy chain in firelight. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### pip-s-cellars.png | Pip's cellars
**Status:** generated; final pick noted in the PR.

```
A low stone cellar filling with black water, barrels bobbing, a round innkeeper wading with a lantern toward an iron valve wheel on the flooded back wall. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-lockhouse.png | The Lockhouse
**Status:** generated; final pick noted in the PR.

```
A crowded inn common room, wet townsfolk packed shoulder to shoulder, a tiny old woman standing on a table calming them with raised hands, a hearth glowing. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### the-gate-at-dawn.png | The gate at dawn
**Status:** generated; final pick noted in the PR.

```
A great bronze gate sliding down between stone piers in gray dawn light, a long human chain hauling a rope, a figure working a jack and chain at the slot, spray in the air. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

### dawn-over-tollbrook.png | Dawn over Tollbrook
**Status:** generated; final pick noted in the PR.

```
A low river town at sunrise, wet roofs and muddy streets, a stone weir with a closed gate in the background, townsfolk wading out to look. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 47:20 --v 9 --no color, gray wash, text, border, frame
```

## The Gullet (Dec 18, 2026)
One-page dungeon, unlisted. Generated Dec 18, 2026. Add `--sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png` to the prompt. Processed file lives at `source/modules/fantasy-the-gullet/art/the-gullet.png`.

### the-gullet.png | The Gullet (banner, 4:1)
**Status:** Final: job `833c6f4e-2c89-446b-8be7-144200a95852` image 1 (top-left), 2250 wide, unsharp + 8 gray levels.

```
A huge dome of wet earth heaved up out of a marsh field at dusk, a ragged mouth in its side dripping thick slime, glistening ropes of goo hanging from the lip, a few tiny villagers with lanterns standing in the reeds. Wide establishing shot. Style: black and white pen-and-ink woodcut engraving, heavy crosshatching and stipple, pure black and white, high contrast, monochrome, wet marsh mood, no text, no lettering, no border. --ar 4:1 --v 9 --no color, gray wash, text, border, frame
```
