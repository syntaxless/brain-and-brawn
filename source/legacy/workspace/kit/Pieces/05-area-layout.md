# Area layout

The standard page for one location: banner, opening paragraph, read-aloud box, then a two-column block with the Steward box on the left, and the Ranges table and Ways through on the right. Start every area on a new page.

Copy this into your module and replace the sample text:

```markdown
<div style="break-before:page"></div>

## The Area Name

[[ART|The Area Name|One-sentence art brief.]]

One short paragraph: size, light, sound, smell.

:::read
Read-aloud text.
:::

@@two
:::steward
- **The threat.** ...
:::
@@|
**Ranges.**

| Thing | Range | Use the high end when |
| --- | --- | --- |
| A foe | 4 to 6 Brawn, a strike of 1d4 to 1d6 | the hero is in the open |

**Ways through.**

- **Fight it.** ...
- **Go around it.** ...
@@end
```

Notes:

- One area per page, two pages at most.
- Every obstacle gets at least three ways through.
- The left column stays shorter than the right if you can manage it.
