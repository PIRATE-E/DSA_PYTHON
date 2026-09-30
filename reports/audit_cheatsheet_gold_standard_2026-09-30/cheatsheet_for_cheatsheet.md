# 📜 Cheat Sheet for Cheat Sheets — The Gold-Standard Authoring Law (v1.0)

> **What this file is:** THE canonical template + rulebook for every master cheat sheet in `DSA_PYTHON`. Any AI agent or human who authors, audits, or repairs a cheat sheet MUST obey this document before touching a single line. Its purpose: **all cheat sheets at the same tier must look identical** — same sections, same order, same headers — so the learner builds *muscle memory* (eyes always know where to look) and any maintenance AI knows *the one obvious home for every fact*.
> **Why this law exists:** Before this law, each topic's guides were written fresh and drifted generation-by-generation (see `facts.md` §6). Structure is rigid and hard to change later — that rigidity is only acceptable if the skeleton is *complete* up front. This law is that complete skeleton. Nothing important is left homeless.
>
> **Precedence order:** `AGENTS.md` (constitution) → **this file** (cheat sheet law) → `context.md` (per-file work order) → `facts.md` (reference only). On conflict, ask the human; never guess.

---

## 🌳 PART 1 — The Three-Tier Cheat Sheet Tree

Every cheat sheet lives at exactly ONE tier. **One fact, one home**: every piece of information is OWNED by exactly one tier; all other tiers may only LINK to it, never duplicate it.

```text
DSA_PYTHON Cheat Sheet Tree
=================================================================================

TIER 0 — TOPIC UMBRELLA MASTER GUIDE  (one per topic folder)
   Job: WHOLE-TOPIC landscape + routing. "Which domain does this problem belong to?"
   Never holds: templates, trap archives, problem libraries, per-archetype formulas.
   │
   ├── TIER 1 — DOMAIN MASTER CHEAT SHEET  (one per pattern domain inside the topic)
   │     Job: SELF-CONTAINED WAR CHEST for ONE pattern family.
   │     "Which archetype inside this domain, and what is the exact way to solve it?"
   │     Holds: decision tree, archetype matrix, formula bank, templates,
   │            memory reality, trap archive, problem library — all for ITS domain.
   │     │
   │     └── TIER 2 — VARIATION NOTES  (one per archetype, in the subfolder)
   │           Job: DEEP-DIVE derivation for ONE archetype.
   │           Governed by AGENTS.md §2 (video sources, Target Matrix, Pitfall Archive).
   │           Cheat sheets LINK to these; they NEVER duplicate their derivations.
   │
   └── (TIER 0 also routes to sibling domain sheets via its Domain Registry)
```

### 1.1 The Ownership Matrix — what lives WHERE

| Content | Tier 0 Umbrella | Tier 1 Domain | Tier 2 Variation Note |
| :--- | :---: | :---: | :---: |
| Topic-level mental paradigm (e.g., Recency vs Fairness) | ✅ OWNS | — | — |
| Cross-domain contrast tables + operations/O(1) targets | ✅ OWNS | domain ops table only | — |
| Cognitive difficulty curve across ALL domains | ✅ OWNS | mini-curve of archetypes within the domain | — |
| Unified decision tree (prompt → DOMAIN routing) | ✅ OWNS | decision tree (prompt → ARCHETYPE) | — |
| Disqualification matrix ("when NOT to use X, why it fails") | ✅ OWNS | domain-internal disqualifications only | — |
| Cross-domain Python/CPython memory realities | ✅ OWNS | domain-specific memory reality | — |
| Domain registry + progress map + archetype→problem ownership | ✅ OWNS | — | — |
| Archetype matrix (triggers, invariants, anchors) | routing summary only | ✅ OWNS | — |
| Formula / "way" bank (equations, pointer dances) | — | ✅ OWNS | deeper derivation |
| Code templates | 🚫 FORBIDDEN | ✅ OWNS | illustrative snippets only |
| Trap archive (mistake → why → fix) | 🚫 FORBIDDEN | ✅ OWNS | full pitfall history |
| Problem library (every solved problem + mental model) | 🚫 FORBIDDEN (counts only) | ✅ OWNS (its own problems only) | links back |
| Video sources, full derivations, line-by-line traces | 🚫 FORBIDDEN | 🚫 FORBIDDEN | ✅ OWNS |
| Prerequisite-deferral markers (`⏳ Deferred until …`) | ✅ wherever needed | ✅ wherever needed | ✅ wherever needed |

> **💡 Core Rule — the Duplication Test:** If you are about to write a fact that already exists at another tier, STOP. Link to it instead. The only facts allowed to appear twice are *counts* in the umbrella registry, which summarize — never duplicate — the domain library below.

### 1.2 Current files → their tiers (as-is, 2026-09-30)

```text
01_arrays_strings/notes/
├── array_patterns_master_guide.md ......... Tier 0 (VIOLATION: holds all Tier 1 war chest)
├── prefix_sum.md .......................... Tier 1
├── sliding_window.md ....................... Tier 1
└── two_pointers.md ........................ Tier 1 (FOSSIL — rebuild)

02_linked_lists/notes/
├── linked_list_master_guide.md ............ Tier 0
├── fast_slow_pointers.md .................. Tier 1
└── in_place_reversal.md ................... Tier 1
    (MISSING Tier 1 sheets: sentinel/singly domain, doubly/composite domain — see context.md)

03_stacks_queues/notes/
├── stacks_and_queues_master_guide.md ...... Tier 0 ✅ cleanest tier separation in workspace
├── stacks/stack_patterns_master_guide.md . Tier 1
└── queues/queue_patterns_master_guide.md .. Tier 1
```

---

## 🗂️ PART 2 — Tier 0 Skeleton: THE UMBRELLA (8 fixed sections, U1–U8)

Every umbrella master guide contains EXACTLY these 8 sections, EXACTLY in this order, with EXACTLY these headers (swap only the topic name). Target length: **150–250 lines**. An umbrella must be useful in 30 seconds: it routes, it contrasts, it never teaches archetype internals.

```markdown
# 🗂️ <Topic> Umbrella Master Guide — SDE Interview Landscape & 30s Domain Routing

> **Primary Objective:** Within 30 seconds of reading any <topic> interview prompt, route to the
> correct pattern DOMAIN, know which domain wins and which is mathematically disqualified, and
> know each domain's solved-problem count and entry point.

## 🧠 1. Core Mental Paradigm
## ⚙️ 2. Domain Contrast & Operations Matrix
## 📈 3. Cognitive Difficulty Curve (All Domains)
## 🧭 4. 30-Second Unified Decision Tree
## ⚡ 5. Domain Routing & Disqualification Matrix
## 🔬 6. Python Memory Realities (Cross-Domain)
## 🗺️ 7. Domain Registry & Progress Map
## ⚠️ 8. Cross-Domain Ownership Boundaries
```

### Per-section law

| ID | Section | Purpose | MANDATORY contents | Quality bar |
| :--- | :--- | :--- | :--- | :--- |
| **U1** | Title + Primary Objective | The 30-second promise | Topic name; ONE blockquote promising the routing skill; **always "30 seconds"** — never 15s | Must name what the reader can DO after 30s, not what the sheet contains |
| **U2** | Core Mental Paradigm | The ONE big idea that separates this topic from others | Physical metaphor FIRST, plain English, then the formal contrast (e.g., Recency vs Fairness for Stacks/Queues; pointer custody for Linked Lists; contiguous-memory single-pass for Arrays) | A learner who reads only this section can say what the topic IS about in one sentence |
| **U3** | Domain Contrast & Operations Matrix | How the topic's domains/primitives differ structurally | One table: dimension × domain. Rows must include: guiding invariant, access restriction, Python primitive, **fatal Python trap**, complexity targets O(1)/O(N), core utility | Every row cell ≤ 2 lines; every O() claim explicit |
| **U4** | Cognitive Difficulty Curve | The learning path across ALL domains (learner's #1 request) | One ASCII curve: complexity ▲ vs phases →, each domain plotted with anchor LC problems + phase labels (Gentle → Moderate → Steep/Boss); followed by 2–4 line strategic rationale per phase | Curve ≤ 25 lines; every phase shows WHICH anchors live there and WHY this order is learnable |
| **U5** | 30-Second Unified Decision Tree | Prompt → DOMAIN (not archetype!) | One ASCII tree; exactly 3–5 top-level questions; leaves are DOMAIN NAMES + their Tier 1 sheet link, NOT archetypes | The umbrella tree ends at domains; archetype trees belong to Tier 1 |
| **U6** | Domain Routing & Disqualification Matrix | When to use / when to AVOID each domain | Table with columns: Domain · When to USE (trigger keywords) · When to AVOID · **Why it fails mathematically** · Optimal replacement | The "why it fails mathematically" column is mandatory — this is the Array guide's unique strength, promoted to standard |
| **U7** | Python Memory Realities (Cross-Domain) | Why the Python primitives behave this way | ASCII memory diagram(s) covering the topic's primitives; every trap stated as cost (e.g., `list.pop(0)` → O(N) memmove → O(N²) TLE) | Domain-specific internals stay in Tier 1; here only what a reader needs to CHOOSE the right primitive |
| **U8** | Domain Registry & Progress Map | The routing table + the ownership ledger | Table: Domain · Tier 1 sheet path (link) · #Archetypes · #Solved · Status (🟢/🟡/⬜). PLUS the Ownership Boundaries: any problem claimed by 2+ domains gets ONE explicit owner + a cross-link | Fixes the LC #232 double-claim defect class forever: every anchor appears in exactly ONE registry row's ownership |

---

## 🧮 PART 3 — Tier 1 Skeleton: THE DOMAIN WAR CHEST (12 fixed sections, D1–D12)

Every domain cheat sheet contains EXACTLY these 12 sections, in this order, with these headers (swap the domain name). Target length: **250–450 lines**. A domain sheet is a self-contained war chest: trigger → archetype → formula → template → traps → solved library.

```markdown
# 🧮 <Domain> Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any <domain> prompt, identify the exact
> archetype, state its invariant and "way", and execute the clean O(?) implementation from memory.

## 🧠 1. Core Mental Paradigm of the Domain
## ⚙️ 2. Primitive Operations & Complexity Contract
## 📈 3. Archetype Difficulty & Progression
## 🧭 4. 30-Second Decision Tree
## ⚡ 5. Archetype Matrix
## 📐 6. Formula & Invariant Bank (The "Way")
## 🐍 7. Code Templates
## 🔬 8. Python Memory Reality
## ⚠️ 9. Trap Archive
## 📚 10. Domain Problem Library
## 📎 11. Variation Notes Directory
```

### Per-section law

| ID | Section | Purpose | MANDATORY contents | Quality bar |
| :--- | :--- | :--- | :--- | :--- |
| **D1** | Title + Primary Objective | The 30-second promise | Domain name; ONE blockquote; always "30 seconds" | Must promise archetype selection + invariant + execution, mirroring the gold Array banner |
| **D2** | Core Mental Paradigm | The domain's ONE physical metaphor | Physical metaphor FIRST (e.g., Conveyor Belt for Fixed Window, Pringles can for Stack, Measuring-Tape Caliper for fast/slow gaps), THEN the formal contrast | No jargon before the metaphor; metaphor must map 1:1 onto the pointer/data movement |
| **D3** | Primitive Operations & Complexity Contract | What operations cost | Table: operation · formal name · what it does · complexity target · Python equivalent | Every operation has an explicit O(); Python column always present |
| **D4** | Archetype Difficulty & Progression | The mini learning curve (learner's #1 request) | ASCII curve of THIS domain's archetypes with anchors + phase labels + 1–2 lines of rationale per phase | Even tiny domains (2 archetypes) get a 2-node progression; never skip this section |
| **D5** | 30-Second Decision Tree | Prompt → ARCHETYPE | One ASCII tree; 3–5 top-level questions; leaves = archetypes with anchors + 1-line mechanism | Tree ≤ 40 lines; every leaf carries: strategy, action, anchor LC numbers |
| **D6** | Archetype Matrix | The 10-second lookup table | Table: Archetype · Trigger keywords · Core invariant & mechanism · **Requirement column** (e.g., "Sentinel dummy needed?") · Anchor problems | The Requirement column is mandatory (inherited from the Linked List guide's unique strength) |
| **D7** | Formula & Invariant Bank | THE "WAY" per archetype (learner's #1 request) | For EVERY archetype: (a) one plain-English sentence stating the mechanism, THEN (b) the equation / update formula / pointer-dance sequence, THEN (c) the base case or sentinel setup if any | **No orphan formulas** — never a formula without a preceding plain-English sentence. If you cannot state the way in one line, the archetype is not yet understood |
| **D8** | Code Templates | The copy-paste skeleton per archetype | One minimal runnable Python template per archetype (≤ 25 lines each), commented with the invariant lines | Templates are PATTERN skeletons, not solutions to specific LC problems; they must never import the learner's practice files |
| **D9** | Python Memory Reality | Why the Python way works/fails here | ASCII diagram of the domain's primitive internals; every anti-pattern stated with its real cost | Domain-specific only (umbrella owns cross-domain); if the domain has no distinct memory story, cross-link the umbrella U7 and state only the domain delta |
| **D10** | Trap Archive | The mistakes that kill interviews | Every trap in EXACT 3-part form: **Mistake** → **Why it fails mathematically** → **10-second recall fix**. Minimum 4 traps per domain sheet | Traps are drawn from the learner's real pitfall history in Tier 2 notes + the workspace log; never invent traps that did not occur or cannot be justified |
| **D11** | Domain Problem Library | The war chest inventory | Table: # · Problem · LeetCode ID · workspace file link · Archetype · **1-line mental model + key trap** | Every problem solved in THIS domain appears here — and NOWHERE else (umbrella shows counts only). Unsolved-but-planned anchors are allowed only with an explicit ⏳ status marker |
| **D12** | Variation Notes Directory | The bridge down to Tier 2 | One bullet per variation note: link + one-line description of what deeper material lives there | Links must be relative to the repo (never `file:///home/pirate/Desktop/...`-style dead paths); verify link targets exist before writing |

---

## 📄 PART 4 — Tier 2 Interface (Variation Notes)

Tier 2 variation notes (`notes/<domain>/0X_<variation>.md`) are **already governed by AGENTS.md §2** — this law does NOT modify them. Cheat sheets interact with Tier 2 through exactly two contracts:

1. **D12 Directory** (Tier 1) links down to every variation note with a one-line scope statement.
2. **Pitfall feeding** (Tier 2 → D10): when a variation note's Learner Pitfall Archive gains a pitfall, the domain sheet's Trap Archive gains the condensed 3-part form. The full derivation stays in Tier 2; only the 10-second recall form rises.

**FORBIDDEN:** duplicating a Tier 2 derivation (video citations, step-by-step traces, full proof) anywhere in Tier 0 or Tier 1.

---

## ✍️ PART 5 — Universal Writing Rules (The Expressiveness Contract)

These rules apply to EVERY section of EVERY tier. They are the tutor's personal quality instructions, elevated to law — a cheat sheet section that violates them is defective even if all sections are present.

1. **Answer first, inside every section.** The first 1–2 sentences of every section carry the section's main point. Examples and caveats come after.
2. **Physical metaphor before mathematics.** Every abstract concept is introduced with a physical, intuitive metaphor (conveyor belt, caliper, spring-loaded tray) BEFORE any formula or technical term. The metaphor must map 1:1 onto the actual pointer/data movement.
3. **No orphan formulas.** Every equation is preceded by a plain-English sentence explaining what it calculates and why it matters. A formula that needs reverse-engineering is a defect.
4. **No code shorthand as explanation.** Code illustrates; it never replaces plain English. State the mechanism in words FIRST, then show the snippet as a visual aid.
5. **Define jargon inline.** First use of any technical term gets a 4–10 word plain-English meaning in parentheses immediately after it. Assume a second-language English reader.
6. **One rule per bullet.** Never fold two rules into one line. Sub-points get their own bullets.
7. **Self-contained sections.** No "as mentioned above." Repeat the small context a reader needs; each section must make sense alone (30-second recall after months away depends on this).
8. **The Expressiveness Bar (per section):** a section is sufficiently expressive when the learner can (a) decide in ≤ 10 seconds, (b) state the "way" in one line, and (c) recall the trap without re-reading. If any of the three fails, the section is verbally structured but not expressive — rewrite it.
9. **Every archetype carries its "way".** An archetype without a one-line mechanism + formula/dance in D7 is an empty label, not an archetype.
10. **Every claim carries an anchor.** Every archetype, trap, and formula row cites at least one LC number or one workspace file. No invented problems, no invented benchmarks, no invented pitfalls — if it is not verifiable in the workspace or the log, it does not go in.
11. **Target Matrix awareness.** For any complement/lookup hashing pattern, explicitly state whether Target = 0 ⇒ Lookup Key == Storage Key, or Target ≠ 0 ⇒ Lookup Key ≠ Storage Key (AGENTS.md §2 mandate — this is why Prefix Sum's Target Matrix is a permanent D7 asset).
12. **Prerequisite gating everywhere.** Any content depending on an uncovered roadmap topic is marked `⏳ Deferred until <topic> is covered` — never silently introduced (Queue guide's "[Topic 5 Preview]" is the model).

---

## 🎨 PART 6 — Formatting Law

1. **Markdown headers exactly as specified** in PART 2 / PART 3 — same emoji, same numbering, same order. This IS the muscle-memory contract.
2. **ASCII only for diagrams — NEVER Mermaid.** Every ASCII block opens with a `Title:` line explaining what it shows, inside a fenced ```text block.
3. **Fixed emoji palette** (workspace standard): 🧠 paradigm · ⚙️ operations · 📈 curve · 🧭 decision tree · ⚡ matrix · 📐 formulas · 🐍 templates/code · 🔬 memory · ⚠️ traps · 📚 library · 📎 directory · 🗺️ registry · ⏳ deferred · 🟢/🟡/🔵/🔴 progress markers.
4. **Math in LaTeX** (`$...$` inline, `$$...$$` display) — matching existing guides.
5. **Tables are GFM** (`:---` alignment allowed). Wide tables may split into two; never let a cell exceed ~2 lines.
6. **Line budgets:** Umbrella 150–250 lines total · Domain sheet 250–450 lines total · decision tree ≤ 40 lines · curve ≤ 25 lines · single template ≤ 25 lines. Budgets prevent both bloat and starvation; exceeding a budget means content belongs at a different tier.
7. **The timing promise is always "30 seconds."** The 15-second variants are retired.
8. **Links are repo-relative.** Never absolute `file:///home/pirate/Desktop/...` paths. Every link's target must be verified to exist at authoring time.
9. **Progress honesty:** solved = listed in D11; scaffolded/unsolved = ⏳ marked; never present a planned problem as solved.

---

## 🚚 PART 7 — Migration Map (current content → target home)

The per-file work order with acceptance checklists lives in `context.md`. Summary of the moves:

| Content | Today | Target home |
| :--- | :--- | :--- |
| Array §3 templates (11) | array umbrella | Distribute: → two_pointers D8 (Archetypes 1–2), → sliding_window D8 (Archetypes 3–6), → prefix_sum D8 (Archetypes 7A–7E) |
| Array §4 problem library (23 rows) | array umbrella | Distribute rows to each domain's D11; umbrella U8 keeps counts + links |
| Array §2 disqualification matrix | array umbrella | STAYS (promoted to standard U6) |
| Array §5 traps (6) | array umbrella | Window traps → sliding_window D10; global negative-number rule → umbrella U6 |
| Stack §4 Monotonic Taxonomy + Golden Rule | stack pillar | STAYS (fills D7) — the crown jewel |
| Queue §3 curve + §6 memory + §7 modulo bank | queue pillar | STAY (fill D4, D9, D7) |
| Umbrella §1 ops tables + §2 two-pillar curve + §5 memory | stacks_and_queues umbrella | STAY (U3, U4, U7) |
| Prefix Sum Phrase Dictionary + Target Matrix | prefix_sum | STAY (fill D6-adjacent, D7) |
| LC #232 double-claim | stack + queue guides | ONE owner (stack pillar), cross-link from queue (U8) |
| Archetype 8 double definition | queue guide | Resolve per `qa_log.md` Q4 recommendation |
| `two_pointers.md` fossil | 24 lines | Full rebuild as Tier 1 (D1–D12) from existing verified material |

---

## 🆕 PART 8 — New Topic Instantiation Checklist (Topics 04–12)

When a new topic folder is activated, the FIRST documentation act is to instantiate this tree — BEFORE any problem is solved. This prevents the next generational drift.

```text
NEW TOPIC ACTIVATION — mandatory order
=================================================================================
[ ] 1. Create <topic>/notes/ umbrella master guide  (PART 2 skeleton, U1–U8,
       with expected domains listed in U8 even if their sheets don't exist yet,
       each marked ⏳/⬜ honestly)
[ ] 2. Create ONE Tier 1 domain sheet per expected domain (PART 3 skeleton,
       D1–D12; unsolved sections filled with honest ⏳ placeholders — structure
       exists from day one, content grows as archetypes are mastered)
[ ] 3. Register every sheet in the umbrella's U8 Domain Registry
[ ] 4. Log the instantiation in the memory graph (Session Activity Log)
[ ] 5. As each problem is accepted, grow the OWNING domain sheet's D11 library
       (6-Point Post-Problem Sync, AGENTS.md §5) — never a new file, never the
       umbrella
=================================================================================
```

> **💡 The Rigidity Bargain:** Cheat sheets are hard to modify later — that is a feature IF the skeleton is complete from day one. PART 8 exists so every future topic inherits the standard for free, and the learner's muscle memory compounds across all 13 topics instead of resetting at each one.
