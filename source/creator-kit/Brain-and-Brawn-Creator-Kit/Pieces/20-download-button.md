# Download button with tags

The button the official site uses for its modules, for your own web page. It is one link with a title, a short line and small round tags. It is optional: show your counts any way you like.

Paste this into your page, then change the link, the title, the line and the tags. Delete any tag you do not need.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Special+Elite&family=Trade+Winds&display=swap">
<style>
.bnb-dl{display:block;box-sizing:border-box;max-width:520px;padding:15px 18px 13px;background:#000;color:#fff;border:2px solid #fff;text-decoration:none}
.bnb-t{display:block;font:400 clamp(22px,6.4vw,30px)/1.1 'Trade Winds',serif;text-transform:lowercase}
.bnb-d{display:block;margin-top:5px;font:400 clamp(11px,3.2vw,14px)/1.35 'Special Elite',monospace;color:#cfcfcf}
.bnb-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.bnb-chip{display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border:1px solid #777;border-radius:999px;color:#aaa;font:400 11px/1 'Special Elite',monospace;letter-spacing:.12em;text-transform:lowercase;white-space:nowrap}
.bnb-chip svg{width:10px;height:10px;flex:none;fill:none;stroke:currentColor;stroke-width:1.3;stroke-linecap:round}
.bnb-dl:hover,.bnb-dl:focus-visible{background:#fff;color:#000}
.bnb-dl:hover .bnb-d,.bnb-dl:focus-visible .bnb-d{color:#333}
.bnb-dl:hover .bnb-chip,.bnb-dl:focus-visible .bnb-chip{border-color:currentColor;color:inherit}
</style>

<a class="bnb-dl" href="your-module.pdf">
  <span class="bnb-t">your module title</span>
  <span class="bnb-d">Your one-line description or story&nbsp;hook.</span>
  <span class="bnb-chips">
    <!-- Tier: New, Experienced, Advanced or Veteran -->
    <span class="bnb-chip" title="New Players">New</span>
    <!-- Players -->
    <span class="bnb-chip" title="2 or more players"><svg viewBox="0 0 14 14" aria-hidden="true"><circle cx="7" cy="4.2" r="2.6"/><path d="M2.2 12.6c.4-2.8 2.3-4.2 4.8-4.2s4.4 1.4 4.8 4.2"/></svg>2+</span>
    <!-- Sessions -->
    <span class="bnb-chip" title="Two or more sessions"><svg viewBox="0 0 14 14" aria-hidden="true"><circle cx="7" cy="7" r="5.7"/><path d="M7 3.8V7l2.3 1.5"/></svg>2+</span>
  </span>
</a>
```

Notes:

- The `title` text shows when a mouse rests on a tag. Keep it matched to the number you show.
- Put `&nbsp;` between the last two words of your line, so one word is never left alone.
