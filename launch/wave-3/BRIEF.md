# Wave 3: everyday interests (71 blueprints)

The aim: more than 1,500 published Blueprints, for the widest range of people and the interests most of us share. 32 of the 64 subjects had nothing published. This wave gives every one of them at least one plan, and the most common interests more.

`assignments.json` beside this file says which writer has which areas (`pillarId/areaId`).

## How to write each one

Work in a checkout of the branch `publish/interests`. Other writers work here at the same time, each on their own files.

1. Read `GENERATION.md` in full once. Every rule applies. Read the first 500 lines of `blueprints/physical-health/blood-pressure-management.md` once, for tone, length and balance only.
2. For each of your areas, print its pillar and siblings with node (`taxonomy/pillars.json`, `taxonomy/areas.json`). Stay inside your area.
3. Write the JSON draft `drafts/<pillarId>/<areaId>.json` (section 11), 50 full projects. Render it: `node scripts/render-area.mjs drafts/<pillarId>/<areaId>.json`. Check it: `node scripts/validate.mjs --only blueprints/<pillarId>/<areaId>.md`. Fix the draft and repeat until the validator prints OK and the renderer prints no "off target" note.
4. Finish one area completely before you start the next.

## What matters most in this wave

- **A beginner with a normal life.** Someone doing this for joy or because life needs it, with little time and money. The first eight projects must be small wins that need nothing bought.
- **Everybody.** Write for a wide spread of people: ages, budgets, countries, abilities, families and people on their own. Never assume a country, a car, a garden, a partner, children or a religion the area is not about.
- **True.** Do not state a fact you are not sure of. No prices, no legal deadlines, no exam pass marks, no named law unless it is certain and general. Send people to the official body, the maker's instructions or a qualified person instead. Anything about health, children, animals' health, tools, fire, water, money, tax or law says who to check with first.
- **Faith areas** are for people who already hold or are exploring that faith. Speak with respect, take no side between traditions, and point to the person's own teacher or community for rulings.
- **Plain words.** Short sentences. No em or en dashes, no emojis, none of the banned words.

## Do not

Edit any other file, run `npm run build:catalog` or `npm run check`, use git, or start other agents.

## When you finish

Reply with one line for each area: its id, OK or not, and the rendered size. Nothing else.
