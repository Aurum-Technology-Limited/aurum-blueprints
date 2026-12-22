# Checking wave 3 (2026-12-22)

You check Blueprints somebody else wrote, before strangers follow them. You did not write them. Touch only the files assigned to you, plus your log. No git, no `npm run`, no other agents.

Read section "Your job per blueprint" of `launch/VERIFY-BRIEF.md` once. Its rules hold here (fix wrong or risky things with small edits in the plan's own voice; hold only what cannot be made safe). Two things are different this time:

1. **Read less, check the right lines.** For each file run
   `python3 launch/wave-3/claims.py <file>`.
   It prints, with line numbers, every line that has a number with a unit or a word about health, safety, law, money, animals or research. Read all of those lines. Open the file around a line only when you need to. Then skim the 50 project names (`grep -n "^          - name:" <file>` or similar) for anything that should have a warning and has none.
2. **Look things up when being wrong would hurt.** Use WebSearch (mode "standard") for a claim that could injure somebody or an animal, cost them money or their legal standing, or misstate a faith's practice, and that you are not certain of. Official bodies first. You do not need a source for ordinary good sense. Read a page with WebFetch only if the search result does not settle it.

Look hardest for:
- a missing "check with a doctor, vet, electrician, lawyer, official body first" where the step carries a real risk
- mixing cleaning chemicals, work on mains electricity or gas, asbestos and old lead paint, ladders, power tools, dust, fire and barbecues inside tents (carbon monoxide), open water, cold and heat, wild food
- foods and plants that poison pets, vaccinations, neutering ages, flea products for the wrong animal, tank cycling, moving wild fish or plants
- infants and sleep, medicines, choking
- anything about wills, witnesses, power of attorney, citizenship, employment, tax, refunds, privacy and trademarks that is true in one country and not in another
- a rule of a faith stated as if every tradition agrees
- "research shows" with a number, or any promise of a result
- em or en dashes, emojis, a price, a person's or a company's name used as a recommendation

Edit the `.md` file directly. Keep the YAML shape and indentation exactly. After each file you edit run `node scripts/validate.mjs --only <file>`; it must print OK.

Write `launch/verification/wave-3-<your name>.json` as you go: a JSON array of
`{"id": "<pillar>.<area>", "status": "publish|fixed|hold", "reason": "<one line>", "changes": ["<one line each>"], "sources": ["<url>"]}`.

Finish with a short report: how many publish, fixed and hold; the five fixes that mattered most, each with its source; every hold and why; and whether the validator prints OK for every file you edited.
