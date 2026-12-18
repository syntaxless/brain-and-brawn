# Cover (front matter)

Every module starts with this block at the very top of the file. The renderer builds the cover from it: series line, title banner, art, and tagline.

Copy this into your module and replace the sample text:

```markdown
---
title: Your Module Title
setting: Fantasy
module: 1
tier: New Players
tagline: A starter adventure for 3-5 players, played over one or two sessions
cover: art/cover.png
credit: (c) 2026 Your Name
---
```

Notes:

- Tier is how well the players know the game, not character level: New, Experienced, Advanced, Veteran.
- Keep the tagline to one line (about 70 characters).
- The title banner shrinks long titles to fit, but short is better.
- The Revised date is generated on each build and shown in the page footer, not on the cover. Do not type it.
