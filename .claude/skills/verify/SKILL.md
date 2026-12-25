---
name: verify
description: Check a change to this website before calling it done. Use after editing any page, and again after it goes live.
---

# Verify a change to the AI Resources portal

Do this before you say a change is ready. If a check fails, fix it and run it again.

## 1. Run the checker

```bash
python3 .claude/skills/verify/check_site.py
```

It covers every published page: broken internal links and section links, tab links that go nowhere, repeated ids, missing alt text, missing titles, and leftover draft markers such as `[VERIFY]`. It doesn't follow links to other sites, and it can't tell whether a statement is true.

## 2. Look at the pages you changed

Open each one in a browser at full width and at phone width (375px), and read the console for errors. Click what you changed: all five tabs, the "I want to…" links, site search, and a copied address such as `/#policies`.

## 3. Check what the checker can't

- **Links to other sites:** open each one you added or changed. A page that loads can still be the wrong page.
- **Facts:** check names, dates, titles and policies against a source, not memory.
- **Voice:** it's Polk's. Read new sentences against the voice notes in `CLAUDE.md`.
- **Last updated:** change the date on each page you edited.
- **Tool, model and PennChat facts:** follow the sourcing rules under Conventions in `CLAUDE.md`. Several have been wrong before.
- **Scope:** teaching guidance belongs on the pedagogy portal and project listings on pennai.law. Link to them instead of repeating them.

## 4. After it's merged

Open https://resources.pennai.law a minute or two later and check the change there. Test tab links and scrolling on the live site, because the local preview handles both wrongly.

## 5. Report

Say what you ran, what you looked at, and what you didn't check.
