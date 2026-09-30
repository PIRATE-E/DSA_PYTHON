# 🔧 CONTEXT — The Maintenance Agent's Work Order (Per-File, Section by Section)

> **Who you are:** The Cheat Sheet Maintenance Agent. Your mission: bring every cheat sheet in `DSA_PYTHON` to the gold standard defined in `cheatsheet_for_cheatsheet.md` (THE LAW).
> **Read in this order before ANY edit:** `facts.md` (what is true today) → `cheatsheet_for_cheatsheet.md` (the target) → this file (your orders) → `qa_log.md` (pending human decisions).
> **You repair and restructure. You do not author new knowledge.** Every fact you place must already exist, verifiable, in the workspace.

---

## 1. 🛡️ Non-Negotiable Guardrails (read twice before starting)

1. **NEVER delete learner content.** Trap archives, video citations, the Target Matrix, the Phrase Dictionary, the Monotonic Taxonomy, the Golden Rule callout, problem library rows, accepted-problem data — these are irreplaceable. Preserve and RELOCATE/REFORMAT only.
2. **NEVER invent facts.** No invented problems, benchmarks, pitfalls, or complexity claims. Source everything from existing files, the memory log, or the root README. If you cannot verify it, you do not write it.
3. **Follow THE LAW's section order exactly** (U1–U8 for umbrellas, D1–D12 for domain sheets). Same tier = same look, same headers, same order. This is the muscle-memory contract.
4. **One fact, one home.** If a fact already exists at another tier, LINK to it. The only allowed duplicates are counts in the umbrella registry.
5. **All links repo-relative and verified to exist.** Kill every dead `file:///home/pirate/Desktop/...` path on sight.
6. **ASCII only, no Mermaid.** Every ASCII block opens with a `Title:` line inside a ```text fence.
7. **The timing promise is always "30 seconds."** Retire every "15-second" banner.
8. **Progress honesty:** solved = listed in D11; scaffolded/unsolved = explicit ⏳ marker; never present a plan as done.
9. **Pending human decisions (`qa_log.md` Q1–Q5) are BLOCKED.** Do not guess. If the human has not answered, STOP after the P0 defect fixes.
10. **The Expressiveness Bar (LAW PART 5) applies to every section:** plain English before formulas, metaphor before math, no orphan formulas, jargon defined inline, one rule per bullet. A section that is merely "verbally structured" but fails the 10-second-recall test is defective — rewrite it.
11. **After each file:** re-score it against `facts.md` §3 and APPEND the before/after result to `qa_log.md`'s Completion Log (never overwrite entries).
12. **When all files pass:** append one completion entry to the memory graph (`Session Activity Log - DSA_PYTHON`) summarizing the repair.

---

## 2. 📥 Execution Order

```text
P0 — DEFECT KILLS   (no human decision needed beyond qa_log defaults; do these first)
P1 — TOPIC 1 REBUILD (two_pointers rebuild + array war-chest redistribution)  ⏸ BLOCKED until Q1+Q3 answered
P2 — TIER UPGRADES   (Topic 2 + Topic 3 sheets → full U/D skeletons)          ⏸ BLOCKED until Q2 answered
P3 — TREE COMPLETION (Topic 2 missing domain sheets)                          ⏸ BLOCKED until Q5 answered
```

> **💡 Deployment rule:** The human answers `qa_log.md` first; then you execute P0 → P1 → P2 → P3 without stopping.

---

## 3. Per-File Work Orders

### 3.1 ⚰️ `01_arrays_strings/notes/two_pointers.md` — FULL REBUILD (P1)

| Path | Tier | Lines today | Score today | Target |
| :--- | :--- | :--- | :--- | :--- |
| `01_arrays_strings/notes/two_pointers.md` | 1 | 24 | 1.0/10 | Full D1–D12 war chest |

- **KEEP:** Nothing. This is a pre-restructure fossil. The old body (4-step core logic, complexity list) may be absorbed as one line inside D7; the dead `~/Desktop/...` link with the typo'd filename (`01_two_poiner_learn.py`) is DELETED.
- **REBUILD (D1–D12) from verified material only:**
  - **D1:** 30-second banner (promise: archetype + invariant + clean O(N) execution from memory).
  - **D2:** Metaphors from `notes/two_pointers/01_two_pointers_invariants.md` — Canyon bounding-wall squeeze (opposite ends) and Writer/Explorer (same direction).
  - **D3:** Ops table — pointer moves (`low += 1`, `high -= 1`, write-boundary advance) with O(N)/O(1) targets.
  - **D4:** Progression — opposite-ends pair search (LC #167, #11) → same-direction in-place rewrite (LC #26, #88) → fixed-element + two-pointer (LC #15) with mini ASCII curve.
  - **D5:** Decision tree — adapt the right half of the array umbrella's §1 tree (Pairs/Triplets branch).
  - **D6:** Archetype matrix — Opposite-Ends + Same-Direction rows from array §2, PLUS a "Sorted required?" requirement column.
  - **D7:** Formula bank — movement rule (`sum < target → low += 1; sum > target → high -= 1`), area rule (always move the shorter wall, LC #11), writer/explorer invariant (write only when `nums[fast] != nums[slow]`), backward fill from `m+n-1` (LC #88), duplicate-skip loops after a match (LC #15).
  - **D8:** Templates — MOVE `two_pointers_opposite` and `remove_duplicates_in_place` skeletons here from array §3 (per Q1).
  - **D9:** CPython reality — in-place O(1) pointer writes vs auxiliary arrays; list O(1) indexed access; the sorting cost disclaimer (O(N log N)) when input is unsorted.
  - **D10:** Traps — 3Sum duplicate skipping on all 3 pointers; backward-merge overwrite prevention; sorted-requirement trap (unsorted + must return original indices → Hash Map instead).
  - **D11:** Library — 6 problems MOVED from array §4 rows 1–6: LC #167, #11, #26, #88, #15, Amazon OA unique pairs, each with its 1-line mental model preserved.
  - **D12:** Directory → `two_pointers/01_two_pointers_invariants.md`.
- **ACCEPTANCE:** [ ] 12 sections in order [ ] ≤ 450 lines [ ] zero dead links [ ] D11 owns exactly 6 problems [ ] re-score ≥ 10/10 on Tier 1 sections.

### 3.2 🥇 `01_arrays_strings/notes/array_patterns_master_guide.md` — PURIFY INTO PURE UMBRELLA (P1)

| Path | Tier | Lines today | Score today | Target |
| :--- | :--- | :--- | :--- | :--- |
| `01_arrays_strings/notes/array_patterns_master_guide.md` | 0 (holds Tier 1 content — VIOLATION) | 357 | 7.5/10 | Pure U1–U8 umbrella, 150–250 lines |

- **KEEP IN PLACE (umbrella-owned):** §1 decision tree → **U5** (re-time 30s; leaves point to DOMAINS with Tier 1 sheet links); §2 disqualification matrix → **U6** (promoted to standard); the global negative-number monotonicity rule (old §5 trap 6) → **U6** row; the "14 problems" text defect in §4 → fix to 23 (pure text fix, do in P0).
- **RELOCATE DOWN (per Q1):** §3 templates — Archetypes 1–2 → `two_pointers.md` D8; Archetypes 3–6 → `sliding_window.md` D8; Archetypes 7A–7E → `prefix_sum.md` D8. §4 library rows — rows 1–6 → two_pointers D11; rows 7–15 → sliding_window D11; rows 16–23 → prefix_sum D11. §5 traps 1–5 (all window traps) → `sliding_window.md` D10.
- **ADD (new umbrella sections):** **U2** core paradigm (contiguous memory + single-pass O(N) philosophy uniting all 4 families); **U3** domain contrast (family × invariant × complexity target); **U4** learning curve across the 4 domains with anchor phases (Fixed/Variable Window → Prefix Sum ordering by cognitive load); **U7** CPython cross-domain reality (list contiguity, O(1) indexing, why in-place pointer writes beat auxiliary arrays); **U8** Domain Registry — 3 domain sheets, counts only (6 / 9 / 8 = 23 solved), links, ownership boundaries.
- **DO NOT:** leave any template, trap, or library row in this file after P1. The umbrella routes; it never teaches archetype internals.
- **ACCEPTANCE:** [ ] U1–U8 complete, in order [ ] 150–250 lines [ ] zero D-section content remains [ ] U8 counts match domain sheets (6+9+8) [ ] every relocation verified present in its destination file.

### 3.3 🪟 `01_arrays_strings/notes/sliding_window.md` — UPGRADE TO WAR CHEST (P1)

| Path | Tier | Lines today | Score today | Target |
| :--- | :--- | :--- | :--- | :--- |
| `01_arrays_strings/notes/sliding_window.md` | 1 | 82 | 5.0/10 | Full D1–D12 |

- **KEEP:** §1 fixed/variable category tree → folds into **D5**; §2 six archetypes with formulas → **D6/D7** (verify every formula keeps its plain-English first sentence); §3 "When NOT to Use" → **D6** disqualification row + cross-link umbrella U6.
- **ADD:** **D2** metaphors (conveyor belt for fixed windows, caterpillar accordion for variable — per the enrichment log); **D3** ops table (O(1) intake `nums[high]`, O(1) evict `nums[high-k]`); **D4** progression curve (fixed → variable-A longest → variable-B shortest → multi-frequency boss); **D8** the 4 templates MOVED from array §3 (Archetypes 3–6); **D9** CPython (window state lives in a dict/set; O(1) add/evict vs re-summing O(K) per step); **D10** the 5 traps MOVED from array §5 (phantom eviction `high=1` start, coordinate-sum vs span-difference, `dict.fromkeys` multiplicity flattening, premature contraction exit, float division drift); **D11** library — 9 problems MOVED from array §4 rows 7–15 (max_sum anchor, LC #643, #1343, #1423, #209, #904, #3, #76, #424); **D12** directory → `sliding_window/` subfolder (01_fixed_window, 02_variable_window, 03_hard_multi_frequency).
- **ACCEPTANCE:** [ ] 12 sections [ ] all 9 window problems owned [ ] 5 traps present in 3-part form [ ] formulas all have plain-English lead-ins.

### 3.4 🧮 `01_arrays_strings/notes/prefix_sum.md` — UPGRADE TO WAR CHEST (P1)

| Path | Tier | Lines today | Score today | Target |
| :--- | :--- | :--- | :--- | :--- |
| `01_arrays_strings/notes/prefix_sum.md` | 1 | 117 | 5.5/10 | Full D1–D12 (Target Matrix + Phrase Dictionary INTACT) |

- **KEEP (crown jewels — must survive uncut):** §1 decision tree → **D5** (re-time 30s); §2 Interview Trigger Phrase Dictionary → **D6 subsection**; §3 Universal Target Matrix → **D7 core**; §5 six traps → **D10**; §4 subfolder index → **D12**; the `⏳ Deferred until Bit Manipulation` marker stays exactly where it is.
- **ADD:** **D2** metaphor (tape measure / running scoreboard — per `01_target_sum_k.md`); **D3** ops table (O(1) prefix add, O(1) hash lookup, base-case seeding); **D4** progression curve (V1 target-sum → V2 equilibrium → V3 modulo → V4 2D matrix); **D8** the 5 templates MOVED from array §3 (7A–7E); **D9** CPython (dict O(1) hash lookups; why on-the-fly streaming beats pre-built maps — ties to the time-travel trap in D10); **D11** library — 8 problems MOVED from array §4 rows 16–23 (LC #560, #325, #525, #1124, #974, #523, #1590, #304) with their 1-line mental models preserved.
- **ACCEPTANCE:** [ ] 12 sections [ ] Target Matrix and Phrase Dictionary present and uncut [ ] 8 problems owned [ ] base-case bifurcation visible in D7.

### 3.5 🔗 `02_linked_lists/notes/linked_list_master_guide.md` — UPGRADE TO FULL UMBRELLA (P2)

| Path | Tier | Lines today | Score today | Target |
| :--- | :--- | :--- | :--- | :--- |
| `02_linked_lists/notes/linked_list_master_guide.md` | 0 | 65 | 3.5/10 | Full U1–U8 umbrella |

- **KEEP:** §1 decision tree → **U5** (re-time 30s; route leaves to the 4 DOMAIN sheets, not raw archetypes); §2 9-archetype matrix → compress into **U6/U8** routing summary (one-line family essence + domain sheet link; archetype detail belongs to domain sheets); §3 Data-Structure-vs-Pattern contrast → **U3** (expand: singly vs doubly pointer topology, O(1) insert/delete at known node vs O(N) index seek).
- **ADD:** **U2** pointer-custody paradigm (rebinding `a = b` vs mutation `a.next = b` — LINK `singly_linked_list/00_python_pointers_and_memory_model.md`, never duplicate it); **U4** learning curve across the 4 families (sentinel rewiring → in-place inversion → multi-pointer distance/speed → composite cache) with the 15 anchor problems placed into phases; **U7** CPython (heap node objects; object identity `is` vs value equality — link the Tier 2 note); **U8** Domain Registry — 4 domains with the recommended ownership partition: singly/sentinel (LC #707, #203, #21) · in-place reversal (LC #206, #92) · fast/slow (LC #19, #876, #141, #142, #234, #143) · doubly/composite (LC #1472, #430, #146, #460); 15 total; LC #25 marked ⏳ deferred.
- **DO NOT:** add templates, traps, or library rows here. The log's old claim that this file matches the array gold standard is FALSE today (see `facts.md` §4.7) — this upgrade makes it true at UMBRELLA level.
- **ACCEPTANCE:** [ ] U1–U8 complete [ ] registry partitions 15 problems with zero overlaps [ ] 30s banner [ ] all four domain sheets linked (including the two new ones if Q5 approved).

### 3.6 🐢🐇 `02_linked_lists/notes/fast_slow_pointers.md` — UPGRADE TO WAR CHEST (P2)

- **Identity:** Tier 1 · 44 lines · 3.5/10 → full D1–D12.
- **KEEP:** §1 tree → **D5**; §2 matrix (speed ratio + termination + invariant incl. `a = c`) → **D6**; §3 directory → **D12**.
- **ADD:** **D2** Runway & Loop-Remainder metaphor (from `fast_slow_pointers/02_cycle_detection_floyd.md`); **D3** ops contract (O(N) time, O(1) space, termination conditions as the "operations"); **D4** progression (midpoint → cycle existence → cycle entrance → composites #234/#143); **D7** formula bank — 2x/1x speed law, relative-speed-1 catch-up argument, entrance law $L_1 = C - L_2$ and $a = c$, each preceded by its plain-English sentence; **D8** skeletons for midpoint, has-cycle, and cycle-entry (pattern skeletons — NEVER copy the learner's accepted solution files); **D9** CPython (`fast == slow` is object-identity comparison on heap nodes, not value equality); **D10** traps from the existing pitfall archives only — Step-0 suffocation (LC #142), modulo frequency stride vs physical hop (LC #876), step-counter caliper invariant (LC #234), insertion pointer leap misstep (LC #143); **D11** library — 6 problems (LC #876, #141, #142, #234, #143, and LC #19 if the registry assigns it here) with 1-line mental models.
- **ACCEPTANCE:** [ ] 12 sections [ ] every trap sourced from a real pitfall archive [ ] 30s banner.

### 3.7 🔄 `02_linked_lists/notes/in_place_reversal.md` — UPGRADE TO WAR CHEST (P2)

- **Identity:** Tier 1 · 44 lines · 3.5/10 → full D1–D12.
- **KEEP:** §1 tree → **D5**; §2 matrix with its unique "Moving Pointers?" + "Dummy Node?" columns → **D6** (these ARE the requirement column); §3 directory → **D12**.
- **ADD:** **D2** Bookshelf sliding-slot metaphor (from `02_subsegment_reversal.md`); **D3** ops (3-wire splice per leap, O(N)/O(1) contract); **D4** progression (2A whole-list brigade → 2B subsegment leapfrog → 2C K-group ⏳ deferred, LC #25 unsolved); **D7** formula bank — brigade dance (`nxt = curr.next; curr.next = prev; prev = curr; curr = nxt`) and leapfrog 4-step (`then = start.next; start.next = then.next; then.next = pre.next; pre.next = then`), each with plain-English lead-in; **D8** skeletons for 2A and 2B; **D9** CPython (in-place arrow flipping: pure `.next` mutation, zero allocation — rebinding vs mutation distinction); **D10** traps — head-demotion return trap (return `dummy.next`, LC #92), premature overwrite (save `next` before re-pointing), "why `curr` never advances in leapfrog" confusion; **D11** library — LC #206, #92 solved + LC #25 ⏳.
- **ACCEPTANCE:** [ ] 12 sections [ ] both pointer dances in D7 with lead-in sentences [ ] K-group honestly marked ⏳.

### 3.8 🥞 `03_stacks_queues/notes/stacks/stack_patterns_master_guide.md` — UPGRADE TO WAR CHEST (P2)

- **Identity:** Tier 1 · 152 lines · 6.0/10 → full D1–D12.
- **KEEP (crown jewels):** §1 decision tree → **D5**; §2 matrix → **D6** (add "Sentinel/guard needed?" requirement column); §4 Monotonic Stack Taxonomy + Golden Rule of Indices vs Values → **D7**, verbatim; §5 four pitfalls → **D10** (they already follow the 3-part form).
- **CHANGE:** §3 Stack-vs-Queue contrast → REMOVE from this Tier 1 file (owned by the umbrella U3); leave a one-line cross-link. §6 planned itinerary → REPLACE with **D11** (the plan is stale — all 14 were solved).
- **ADD:** **D2** Pringles-can / spring-tray metaphor (currently buried in the §3 table — promote to its own section); **D3** ops table (push/pop/peek, O(1) targets, `list.append`/`list.pop`/`list[-1]`); **D4** progression curve (delimiter matching → adjacent reduction → state tracking → expression parsing → monotonic boss) with the 14 anchors placed by phase; **D8** skeletons (bracket matcher, adjacent reducer, twin-stack min tracker, RPN evaluator, monotonic decreasing index stack — pattern skeletons only); **D9** CPython (list-as-stack: O(1) end operations, why `deque` is unnecessary here, empty-pop `IndexError` guard); **D11** library — all 14 solved problems with 1-line mental models from the memory log: LC #20, #921, #1249 (delimiter) · #1047, #71 (reduction) · #155, #232 (state) · #150, #394 (parsing) · #739, #503, #496, #84, #42 (monotonic), each linked to its `code/stacks/...` file; **D12** directory → the 5 stack subdomains.
- **ACCEPTANCE:** [ ] 12 sections [ ] taxonomy + Golden Rule uncut [ ] D11 lists exactly 14 problems [ ] LC #232 carries the U8 ownership note (see 3.10).

### 3.9 🗄️ `03_stacks_queues/notes/queues/queue_patterns_master_guide.md` — DEFECT FIX + UPGRADE (P0 fix, then P2)

- **Identity:** Tier 1 · 159 lines · 6.5/10 → full D1–D12, contradiction-free.
- **P0 DEFECT FIX (do FIRST, per qa_log Q4 default):**
  1. Matrix row "Archetype 8" keeps **Queue State Simulation** with **LC #225 ONLY** — delete LC #232 from this file (owned by the Stack pillar; leave a cross-link note "LC #232 → see Stack patterns, Archetype 4").
  2. Decision tree branch 4 becomes an **unnumbered** deferred preview: `⏳ DEFERRED PREVIEW: Breadth-First Search [Topic 5/7 Preview]` — unnumbered because nothing queue-BFS is solved yet; fix the current "[Topic 5 Preview]" label (LC #102 is trees/Topic 5, LC #200 is graphs/Topic 7).
- **KEEP:** §1 Recency-vs-Fairness → trimmed into **D2** (full contrast stays in umbrella U3); §2 ops → **D3**; §3 curve → **D4**; §4 tree → **D5** (with the Q4 fix); §5 matrix → **D6**; §6 memory → **D9**; §7 modulo invariants + Full-vs-Empty → **D7** core.
- **ADD:** **D8** skeletons (ring buffer with size counter, stream time-window eviction, monotonic deque front/back pruning — pattern skeletons, NOT the scaffolded LC #622 solution); **D10** proper archive — Full-vs-Empty ambiguity + size-counter vs dummy-slot protocols, ghost candidate re-registration during pass 2 (registration guard), empty-deque `popleft()` IndexError, `deque[i]` O(N) random-access trap; **D11** honest library — every queue problem marked ⏳ (LC #622 scaffolded/unsolved, LC #239/#933/#346/#641 planned), zero fake "solved" rows; **D12** directory → `queue_fundamentals/`, `circular_queue/`, `monotonic_deque/`.
- **ACCEPTANCE:** [ ] zero self-contradictions (one Archetype 8 definition) [ ] 12 sections [ ] D11 honest with ⏳ markers [ ] 30s banner.

### 3.10 🗂️ `03_stacks_queues/notes/stacks_and_queues_master_guide.md` — UMBRELLA PURITY PASS (P2)

- **Identity:** Tier 0 · 148 lines · 5.5/10 → full U1–U8 (cleanest structure in the workspace — finish the job).
- **KEEP:** §1.1 both ops tables → **U3**; §1.2 nature contrast → **U2/U3**; §2 two-pillar difficulty curve → **U4** (the model asset — keep the status line accurate); §3 unified tree → **U5** (route leaves to the two PILLAR SHEETS; archetype hints may remain, but the destination is the pillar, not the archetype); §5 memory realities → **U7** (keep the `deque[i]` O(N) warning); §4 unified 8-archetype matrix → COMPRESS into **U6** (archetype detail belongs to the pillar sheets; umbrella keeps a pillar-routing summary).
- **ADD:** **U8** Domain Registry — 2 pillar sheets (+ 5 stack subdomains, 3 queue subdomains as Tier 2 rows), counts (Stack 14 solved · Queue 0 solved), and the OWNERSHIP LEDGER: **LC #232 → Stack pillar (Archetype 4)** · **LC #225 → Queue pillar** — this single ledger kills the double-claim defect class permanently.
- **ACCEPTANCE:** [ ] U1–U8 in order [ ] zero archetype-level duplication with pillar sheets [ ] registry + ownership ledger present [ ] 30s banner.

---

## 4. 🌳 Structural Completion (P3 — BLOCKED pending Q5)

Topic 2 has 4 pattern families but only 2 domain sheets. Default plan (execute only after Q5 approval): create TWO new Tier 1 sheets per LAW D1–D12, sourced ONLY from existing verified material (subfolder notes + memory log + master guide matrix):

| New file | Domain | Owns (D11) |
| :--- | :--- | :--- |
| `02_linked_lists/notes/sentinel_rewiring.md` | Pattern 1: Sentinel Rewiring + node anatomy | LC #707, #203, #21 |
| `02_linked_lists/notes/composite_cache.md` | Pattern 4: Composite Cache (Doubly + Hash Map) | LC #1472, #430, #146, #460 |

Then register both in the linked list umbrella's U8 and confirm the 15-problem partition remains overlap-free (3 + 2 + 6 + 4 = 15).

---

## 5. ✅ Global Definition of Done (validation protocol)

- [ ] Every sheet passes its tier's checklist (U1–U8 / D1–D12: complete, in order, exact headers).
- [ ] Scorecard re-run: every Tier 1 sheet scores full marks on the D-criteria; every umbrella full on U-criteria. Before/after table appended to `qa_log.md`.
- [ ] Duplication test passes: every solved problem appears in exactly ONE D11 across the whole workspace; every other mention is a link or a count.
- [ ] Link audit: zero dead paths, zero Desktop paths, all relative, all verified.
- [ ] "30 seconds" banner everywhere; zero remaining "15-second" strings.
- [ ] ASCII-only diagrams; every ASCII block has a `Title:` line; zero Mermaid.
- [ ] Facts audit: no invented problems, traps, or benchmarks (spot-check every D10/D11 row against the memory log).
- [ ] Every umbrella U8 registry matches the root README counters.
- [ ] Completion entry appended to the memory graph (`Session Activity Log - DSA_PYTHON`).
