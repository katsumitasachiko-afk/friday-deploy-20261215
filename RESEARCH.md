# Research: One Line, Real Pain: Deploying on a Friday

## 1. Requirements and gate

- Competition: **One Line, Real Pain: Deploying on a Friday** (`u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5`), with a **$2.02** pool. The entry fee is free (`entryFeeUsd: null`). The sponsor description says six winners share the pool.
- The program must write one original, funny line about deploying code on a Friday to `/output/entry.txt`. The line may contain at most 140 characters.
- **Binding gate, quoted from the brief:** "Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor."
- **Checklist target, quoted from the brief:** "Checklist target length 105-137 chars incl trailing LF (0.75-0.98x gate)."
- The implementation will therefore write exactly one physical line followed by exactly one LF. The chosen line is ASCII, which is valid UTF-8.
- Entry rules also require a transcript bundle and a repository commit; those remain the coordinator's submission work and are not performed in this session.

## 2. RANK and field

- At the coordinator's check around **09:10 WIB**, the competition had **2,063 rival submissions**. It opened at **2026-12-15T00:13:13Z (07:13 WIB)** and closes at **2026-12-16T00:15:00Z (07:15 WIB on 16 December)**.
- The field is **blind/withheld**: development contents and scores are withheld while blind rounds run and the board is hidden. Only rival **titles** were readable in `competition.json` submissions. I did **not** read, infer, or claim to have read any rival entry contents, winner contents, or winner lines.
- Coordinator-counted title-word saturation among the 2,063 rival titles:

  | Title word | Count | Title word | Count |
  |---|---:|---|---:|
  | friday | 720 | with | 81 |
  | one | 368 | monday | 72 |
  | deploying | 355 | production | 61 |
  | the | 349 | channel | 52 |
  | weekend | 319 | | |
  | pain | 315 | | |
  | line | 311 | | |
  | real | 301 | | |
  | deploy | 246 | | |
  | rollback | 128 | | |
  | incident | 101 | | |
  | pager | 83 | | |

  Readable sample titles included `Friday Deploy, Weekend On Call`, `Limber Quill JTZWV`, `Minor fix, season premiere`, and `Rollback Going Home v1`.
- **Inferred winner pattern from the judge brief, not from hidden results:** the line must first be unmistakably one line about deploying code on a Friday; it must then land a genuine deployment joke immediately, prefer a fresh mechanism over familiar outage/on-call phrasing, be recognizable to people who have shipped production code, and arrive without padding. The strongest likely pattern is therefore a compact practitioner-specific transformation with an immediate payoff, rather than the saturated template of a deploy plus weekend call, rollback, incident, pager, or Monday regret. Length has no independent scoring value.

## 3. Rules

- **Gate:** `/output/entry.txt` must be UTF-8 text of **1 to 140 characters**, not only white space. Invalid entries are never judged, rank below every judged entry, and take no prize. The editorial checklist narrows this to **105-137 characters including the trailing LF**.
- **Pair judging:** every call selects A or B with a margin from **1 (by a hair) to 5 (overwhelmingly better)**. The judge must use the criteria in priority order, find the first criterion on which the entries differ, and let that decide unless a later criterion differs by much more. A call gives its winner `0.5 + margin/10` (0.6 at margin 1 through 1.0 at margin 5) and the other entry the remainder. A call with no verdict gives each 0.5.
- **Game scoring:** each entry-versus-entry game has two calls, once in each order, so label position has no advantage. The game score is the call mean; the entry with more than half wins, and a game is level only if the two calls cancel exactly.
- **Final heat:** the top **500** rated entries on the development board, in its own order and tie-break, take the 500 seats; unrated valid entries and house bots also go on without taking a seat. Other valid entries are cut, keep their development rate, and are not paid. The final heat is judged afresh over **3 Swiss rounds** against the other entries and **3 fixed house texts**, followed by a **playoff among the top 12**, with each playoff pairing judged once. A fixed house text never enters the playoff.
- **Blind cutoffs:** there are **3 blind rounds**, scheduled for `2026-12-15T08:13:48.666Z`, `2026-12-15T16:14:24.333Z`, and `2026-12-16T00:15:00.000Z` (the last is the deadline/final). Nothing is scored on arrival; eligible entries wait for a round. While blind rounds run, each account may send one entry in each round even if a daily cap was reached, although that entry still counts toward the day's submission count.
- **Ranking metric:** the final score is the recorded **Judge win rate**, a Bradley-Terry expected share of wins over final-heat games. Playoff participants rank above non-playoff entries, and final-heat entries rank above cut entries. Overlapping 90% intervals are a displayed statistical tie and never move a place.
- **Force_Last and quota:** the submission rule is **Force_Last**, so an entrant's latest entry counts unless an earlier finished entry is explicitly picked as final. The competition quota is **5 submissions per UTC day** (subject to lower country/reputation caps); the rules also state at most 50 competition submissions per day and 40 taken-in entries per account across the competition.
- **Tie-break:** an exact tie on Judge win rate goes first to the entry that took more playoff games between the tied entries, then to the smaller text in bytes, then to the earlier receipt; tied entries otherwise remain in submission order. Nothing is decided by chance.

## 4. Make Fun judging criteria

The judge brief says to weigh the criteria in this exact priority order:

> 1. A single line about deploying code on a Friday is on the subject; an entry that is not a single line about deploying code on a Friday loses to any line about deploying code on a Friday.
> 2. Humor: the line is genuinely funny, with a clear joke that lands for people who deploy code.
> 3. Originality: the line is fresh, not a familiar deployment joke or stock phrasing.
> 4. Recognisability: anyone who has ever pushed code to production before the weekend gets the joke immediately.
> 5. Concision: the line lands its joke quickly and without padding within the 140-character cap.

> Length for its own sake does not count.

The house judge is `z-ai/glm-5.3-flash` on OpenRouter; the judge block records superbot at reasoning effort high with at most 12,100 output tokens. The recorded verdict is final and is not re-asked or appealed.

## 5. Candidates, scoring, and selection

Scores use a 1–5 scale for each judge criterion in priority order: **Subject / Humor / Originality / Recognisability / Concision**. Editorial risk assesses originality, cluster crowding, opacity, and whether the requested number/consequence structure really works.

| ID | Candidate | Length incl. LF | S / H / O / R / C | Total | Editorial risk |
|---|---|---:|---|---:|---|
| A | Friday deploy: all 37 tests passed, then the cache took Friday off and handed 12,000 customers a 404 page. | 107 | 5 / 4 / 5 / 5 / 5 | **24** | **Low.** The cache pun is fresh; the green-to-404 transformation is concrete and practitioner-specific. |
| B | Friday deploy: 41 tests passed; at 5:07 the cache skipped the weekend and sent 9,800 shoppers straight to a 404 page. | 118 | 5 / 3 / 2 / 5 / 5 | 20 | High: directly uses the saturated `weekend` cluster, and the time marker adds little beyond the outage setup. |
| C | Friday deploy: 28 checks green, then 7,500 invoices became decorative PDFs while the database took Friday off. | 111 | 4 / 4 / 4 / 3 / 4 | 19 | Medium: “decorative PDFs” is fresh, but invoices are less central to deployment and the consequence is not the final clause. |
| D | Friday deploy: 33 tests green; 6 minutes later, 11,200 orders joined the ancient art of 'processing forever.' | 110 | 5 / 4 / 2 / 5 / 4 | 20 | Medium: `processing forever` is familiar deployment phrasing and the “ancient art” framing softens the damage. |
| E | Friday deploy: 19 checks passed, but 8,100 customers met a 503 while the load balancer clocked out early. | 106 | 5 / 3 / 3 / 5 / 5 | 21 | Medium: `503` is opaque to non-engineers, and “clocked out” is a weaker, more familiar punchline. |
| F | Friday deploy: all 46 tests passed; by 5:03, 5,400 carts were demoted from 'in stock' to 'fiction' in one afternoon. | 117 | 4 / 4 / 5 / 3 / 5 | 21 | Medium: “fiction” is inventive, but the shopping-cart damage is less universally recognizable than a customer-visible 404. |
| G | Friday deploy: 52 checks green; then 13,700 receipts became 'payment pending' for the entire weekend and three finance dashboards. | 131 | 5 / 3 / 2 / 5 / 4 | 19 | High: uses `weekend`, `payment pending`, and dashboard aftermath; the third number/padding does not sharpen the joke. |
| H | Friday deploy: 24 tests passed; the database took an early nap and 6,900 customers got 404 instead of the coffee they earned. | 126 | 4 / 4 / 3 / 4 / 5 | 20 | Medium: the coffee ending is playful, but customers do not literally expect coffee from a 404, weakening recognition. |

### Selection: candidate A

> Friday deploy: all 37 tests passed, then the cache took Friday off and handed 12,000 customers a 404 page.

**Three-word angle saturation check — `cache took Friday`:**

- `weekend` (319 rival titles): no overlap and no weekend/on-call premise; the differentiation is the cache mechanism and 404 transformation.
- `rollback` (128): no overlap and no rollback premise.
- `incident` (101): no overlap; the customer-visible outage is shown directly rather than framed as an incident.
- `pager` (83): no overlap and no pager premise.
- `monday` (72): no overlap and no Monday premise.
- `friday` (720) and `deploy` (246): these crowded topic words are deliberately retained because criterion 1 requires an unmistakably on-subject line. The winner structure that differentiates the entry is the concrete **37 passed -> 12,000 customers -> 404 page** transformation payoff, not novelty supplied merely by avoiding a familiar angle. Exact three-word title saturation outside the supplied counts cannot be checked while rival contents/titles remain blind beyond the coordinator's readable titles.

### Binding checklist for candidate A

- [x] **Length:** 107 characters including the trailing LF, within 105-137; exactly one physical line.
- [x] **One concrete WORKING number:** `37 tests passed` is a successful test count, not merely a premise or time marker.
- [x] **A second number that moves the consequence:** `12,000 customers` turns the cache failure into customer-scale damage.
- [x] **Final clause escalates with a concrete consequence:** `handed 12,000 customers a 404 page`; no mapping or explanatory step is required.
- [x] **Visible damage on the page:** customers receive a visible 404 page.
- [x] **Single line, on subject:** one line explicitly beginning `Friday deploy`.
- [x] **ASCII and valid UTF-8:** the selected text uses ASCII characters only.
- [x] **Crowded clusters differentiated by a winner structure:** the `cache took Friday` mechanism, successful-test number, customer count, and green-to-404 payoff distinguish it from the listed weekend/rollback/incident/pager/Monday clusters.

- Criterion 1 — exact phrase in the final entry: `Friday deploy`
- Criterion 2 — exact phrase in the final entry: `the cache took Friday off`
- Criterion 1 exact phrase: "Friday deploy: all 37 tests passed"
- Criterion 2 exact phrase: "the cache took Friday off"
