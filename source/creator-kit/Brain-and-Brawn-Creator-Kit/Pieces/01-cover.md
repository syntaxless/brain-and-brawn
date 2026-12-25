# Cover (front matter)

Every module starts with this block at the very top of the file. The renderer builds the cover from it: series line, title banner, art, and tagline.

Copy this into your module and replace the sample text:

```markdown
---
title: Your Module Title
setting: Your Setting
module: #
tier: Player Tier
tagline: Your one-line description or story hook goes here
cover: art/cover.png
credit: (c) 2026 Your Name
---
```

Notes:

- Setting is Fantasy, Western, Sci-Fi, Modern, Victorian or your own. Module is its number in your series.
- Tier is how well the players know the game, not character level: New, Experienced, Advanced, Veteran.
- The tagline is a one-line description or story hook (about 70 characters).
- The title banner shrinks long titles to fit, but short is better.
- The Revised date is generated on each build and shown in the page footer, not on the cover. Do not type it.
