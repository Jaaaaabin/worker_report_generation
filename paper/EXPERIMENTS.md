# Experiments Needed for the Revision

Companion to `REVISION.md`. This file covers the reviewer points that need new runs or new analyses: what to run, what code changes it needs, and what it costs.

Evidence: repo at `25dcf9e`, `backend/session_exports/` (22 files), `res/study_summary.json`, git history, the manuscript, and `Response to reviewer.docx`. All numbers below were computed from the saved exports. None of them needed new API calls.

---

## 0. BLOCKING: decide the dataset first

Every rerun below depends on which conversations the paper reports.

- **Manuscript Table 1 = commit `1b174c7`.** That commit's `res/study_summary.json` reproduces every Table 1 value. It covers 22 sessions and 72 turns, judged by `gpt-4o-mini`, `gemini-2.5-flash` and `claude-3-haiku`.
- **That set was scripted test scenarios.** The commit message says "synthetic conversations touching edge cases". Each session lasted 10–35 s and ran back to back with the next. The user turns are designed cases:
  - 5 clean scenarios.
  - low-information answers ("Framing work." / "Three people.").
  - off-topic chatter ("thinking more about lunch").
  - a mid-conversation correction.
  - refusals ("just write something standard").
  - typo-heavy input ("tdy we lifted frm'd wall pnels").
- **The current set (`25dcf9e`) is also synthetic.** `local_regen_session_exports.py` regenerated it with a `gpt-4o-mini` simulated user, and the user turns reuse that script's scenario texts word for word. The script is git-ignored.
- **No participant data exists anywhere in the repo** (searched 2026-10-30):
  - every data-like file in the working tree, including git-ignored ones.
  - all 13 `backend/session_exports_regen_*` folders. They hold intermediate regenerations of the same 22 session IDs, all synthetic.
  - all branches (`main`, `evaluation`, `origin/*`), the reflog, stashes, and unreachable git objects.
  - every file path ever committed.

  The only session exports ever committed are the two synthetic sets above. `C:\dev\auto-report` holds only this repo and `asce-paper.docx`.
- **`EVALUATION.md` is misleading.** Its line 14 says the guide covers "saved real session exports" and that "the synthetic session generator has been removed from the repo." The committed exports are synthetic, and the generator is still in the working tree, just git-ignored.

**How the conversations were produced** (from Codex logs, `~/.codex/history.jsonl` and `~/.codex/sessions/2026/08/`, read 2026-10-30):

| When (local) | Instruction to Codex | Result |
|---|---|---|
| Aug 7, 17:03–17:38 | — (before Codex was used that day) | 5 small exports (2–5 KB each). Origin and content unknown. Deleted by Codex on Aug 10 after "remove the old export ones". The logs record only their names and sizes. |
| Aug 10, 11:42 | "try to do a few conversations in this newly updated version" | Codex (`gpt-5.4`) wrote user turns as hard-coded lists and fed them to the live CARES pipeline. |
| Aug 10, 13:35 | "Restart chats… 5 CHATS… edge cases of not giving much information 3 chats… 2 more chats that just answering irrelevant content, in total 10 chats" | The 10 sessions at 13:36–13:38. |
| Aug 10, 15:37 | "implement two chats for each of the following: 4 5 6 7 8" | `generate_synthetic_sessions.py` (12 scripted scenarios: contradiction, noisy, out-of-order, retrieval-hard, vague, typo-heavy) = the 12 sessions at 15:41–15:46. |
| Aug 10, 16:25 | "remove the test-related gen_sessions.py which is synthetic" | Generator deleted; `EVALUATION.md` updated to say so. Commit `1b174c7` = these 22 sessions = **manuscript Table 1**. |
| Aug 11, 10:03–10:57 | "regenerate… synthetic conversations, grounded from the existing ones"; upgrade judges | `local_regen_session_exports.py` with a `gpt-4o-mini` simulated user, git-ignored at 10:31. Commit `25dcf9e`. |

So in every evaluated session, **the user side was written by an LLM**: Codex's `gpt-5.4` (scripted turns) for `1b174c7`, and `gpt-4o-mini` (simulated user) for `25dcf9e`. **The assistant side is the real CARES pipeline** (gpt-4o with RAG), so the metrics do measure the system, but on simulated users. No step in the logs involves students using the system.

The manuscript describes 15 human participants in 5–10 minute sessions. That rules out Option A unless the student sessions were run on another machine (§9 of `REVISION.md`); otherwise Option B applies. The two options:

- **A. Participant exports exist elsewhere.** Copy them into a new folder, such as `backend/session_exports_participants/`, and run every evaluation below on them. Report synthetic runs only as a separate, labeled controlled experiment.
- **B. No participant exports exist.** Rewrite the evaluation as a controlled evaluation with simulated users. Remove the user-study framing from the abstract, Methods (Steps 1–4), Results and Limitations. Disclose the simulator model and the scenario design.

The rest of this plan works under either option. Under A, run the evaluations on participant data. Under B, run them on regenerated synthetic data.

---

## 1. Which reviewer points need new runs

| # | Reviewer point | What it needs | New conversations? | New judge calls? |
|---|---|---|---|---|
| 2 | Eligible counts and inter-judge agreement | Statistics from saved votes (§E1) | No | No |
| 7 | Faithfulness ~0.7 too low for safety | Diagnosis, metric fix, grounding ablation (§E2) | E2b only | Yes |
| 3 | Report accuracy and completeness not evaluated | Field-level evaluation of `report_data` (§E3) | No | Optional |
| 8 | Do answers address real safety concerns? | Expert review of safety statements (§E4) | No* | No |
| 6 | Small sample | Depends on §0 (§E6) | Option B only | Yes |
| 5 | Analysis & Recommendations not explained | Save it to exports; optionally evaluate it (§E4) | Yes, to capture it | Optional |
| 1, 4a, 4b, 9, 10 | Text-only | — | No | No |

\* E4 needs no new conversations for the chat turns. Reviewing the Analysis & Recommendations section requires saving it first; see E5.

---

## Diagnosis: where the metrics are low (from the saved records)

Computed on both synthetic sets. The current set is `25dcf9e` (90 turns). The old set is `1b174c7` (72 turns). Breakdown by the field the assistant asked about:

| Turn asks about | Turns | Retrieval proxy | Turns with context | Faithfulness (n turns) |
|---|---|---|---|---|
| Task progress | 29 | 0.06 | 14% | — (0) |
| Workforce | 22 | 0.01 | 5% | — (0) |
| Materials | 21 | 0.43 | 95% | 0.27 (18) |
| Hazard | 16 | 0.42 | 69% | 0.29 (7) |

| Scenario family | Turns | Retrieval proxy | Faithfulness (n turns) |
|---|---|---|---|
| Wall lift | 21 | 0.49 | **0.88** (5) |
| Sheathing | 21 | 0.20 | 0.13 (6) |
| Cleanup | 20 | 0.07 | 0.29 (6) |
| Interior partitions | 16 | 0.11 | 0.17 (6) |
| Formwork | 12 | 0.06 | 0.00 (3) |

Causes, most important first:

1. **One of the five documents was never indexed.** `4-WFCM-Version2013.pdf` is AES-encrypted. `cryptography` is not installed, so the loader skipped it without an error. The index has 160 chunks: 151 IBC, 4 OSHA fact sheet, 3 wall-lifting, 2 NZ F5, and none from WFCM. The manuscript lists WFCM as part of the corpus.
2. **The corpus covers only one scenario family.** The safety documents cover wall lifting and falls during wall erection. Where the corpus covers the scenario (wall lift), Faithfulness is 0.88. For formwork, saw cutting, sheathing and cleanup it is 0.00–0.29. In those cases the assistant gives general safety advice, and the judges correctly find it unsupported by the IBC text that was retrieved.
3. **Chunks are cut to 600 characters** (`rag_engine.py:264`). Median chunk length is 1,877 characters, and 93% of chunks are longer than 600. The relevance gate, the chat model and the judges all see only that first 600-character snippet.
4. **Retrieval runs on every turn, using the raw user message.** "Five students, one TA" retrieves nothing relevant, and the gate correctly rejects all 8 candidates. Task-progress and workforce turns are 51 of 90 and score 0.01–0.06. That pulls the pooled proxy down to 0.21, while materials and hazard turns score 0.42–0.43.
5. **Claim extraction and prompt issues** (E2): restated user facts are counted as claims, and nothing in the chat prompt forbids advice that has no source.

## Quick fixes, in order of effort

| # | Change | Where | Fixes | Needs new conversations? |
|---|---|---|---|---|
| Q1 | `pip install cryptography`, add it to `requirements.txt`, delete `rag_storage/`, restart | backend | Cause 1; makes the paper's corpus statement true | Yes |
| Q2 | Pass the full chunk text to the gate, the chat context and the saved snapshot. Keep the 600-character snippet only for UI source cards. | `rag_engine.py` `query_rag` | Cause 3 | Yes |
| Q3 | Add public OSHA guidance for the uncovered tasks: concrete/formwork (1926 Subpart Q), hand and power tools (Subpart I), ladders (Subpart X), housekeeping (1926.25), PPE (Subpart E) | `backend/documents/` | Cause 2 | Yes |
| Q4 | Grounding rule in `SYSTEM_PROMPT`, and claim extraction that sees the user's turns | E2a, E2b | Cause 5 | E2a: no; E2b: yes |
| Q5 | Retrieve only on task, materials and hazard turns, or build the query from the task plus the last message. Disclose the change. | `conversation_manager.py` `process_message` | Cause 4 | Yes |
| Q6 | Stronger chat model. `gpt-4.1` is a drop-in replacement for `gpt-4o`. The `gpt-5.x` models on this key would need code changes, because the code sends `temperature` and `max_tokens`. | `LLM_MODEL` | Better adherence to Q4; does not fix 1–3 | Yes |

- **Embeddings** are already `text-embedding-3-large`. A stronger embedding model is not the bottleneck.
- **Keep the judge panel fixed** across before/after runs. Switching to more lenient judges would raise the numbers without improving the system.
- **Optional diagnostic:** re-judge the current set with the old panel (`gpt-4o-mini`, `gemini-2.5-flash`, `claude-3-haiku`). It costs about US$1 and shows how much of the 0.74 → 0.31 drop comes from the judges rather than the data.

**Status (2026-10-30):**
- **Q1 done.** `cryptography` is installed and in `requirements.txt`. The index was rebuilt: 197 chunks, including 37 from WFCM. The old index is kept outside the repo as a backup.
- **Q2 done.** The full chunk text now goes to the relevance gate, the chat context, the saved snapshot and the Analysis prompt. Context is about 7–11k characters per turn, up from at most 2.4k. Source cards keep the 600-character snippet. Exports record `context_text` and `snippet_chars` in `collection_config`.
- **Q3 dropped.** The authors decided to keep the original five documents.
- **Coverage of the existing five documents** (new index, full chunks; relevant candidates out of 8):

  | Scenario | Relevant | Retrieved from |
  |---|---|---|
  | Wall lift | 3/8 | Lifting guidance |
  | Sheathing / ladders | 5/8 | OSHA fact sheet |
  | Formwork | 1/8 | NZ F5 |
  | Cleanup | 1/8 | NZ F5 |
  | Saw cutting | 0/8 | — |

  - Framing materials now also retrieve WFCM.
  - Safety advice for formwork, cleanup and saw cutting cannot be grounded in this corpus.
  - **Q4 (grounding rule) is therefore the main remaining lever.** State the coverage gap in Limitations; the second limitation already mentions the limited corpus.
- **Paper:** the corpus paragraph (Methodology, about line 73) is now accurate, since WFCM is indexed.
- **Q4 done.**
  - Grounding rule in `SYSTEM_PROMPT`: share one or two points from the reference documents and name the document; add nothing that the documents don't support.
    - A first, stricter wording made the assistant share nothing even when relevant OSHA text was in context, so it was revised.
    - Exports record `system_prompt_sha256` in `collection_config`.
  - Claim extraction (`EVAL_CLAIM_EXTRACTION_MODE`):
    - `with_user_turns` (default) shows the decomposer the user's messages, so restated or recapped user facts are not claims.
    - `response_only` reproduces the legacy behavior.
    - Unparseable decomposer output is now `judge_error`, not `no_claims`.
    - The mode is recorded in the evaluation config.
- **Replay tool:** `backend/local_replay_session_exports.py` (git-ignored, per the `local_*` convention).
  - It sends each stored user message, unchanged, through the current pipeline into a new folder.
  - It flags turns where the new assistant asked about a different field than the old one.
- **`summarize.py --result-dir`:** writes figures elsewhere, so `res/` stays the baseline.
- **Two-session test** (e9ac8ebb sheathing, d5bfef9c saw cutting):

  | Variant | e9ac8ebb turn 4 | d5bfef9c turn 3 |
  |---|---|---|
  | Stored baseline, legacy extraction | 0.11 (9 claims) | 0.00 (4 claims) |
  | Baseline, new extraction | 0.67 (3 claims) | no claims |
  | Replay, new extraction | **1.00** (1 claim, cites the OSHA fact sheet) | no context |

  No misaligned turns. Eligible faithfulness turns will drop, so always report n, claims per turn, and the share of turns that give document-based guidance.

### Results: full replay (2026-10-30)

All 22 stored sessions (90 user turns) were replayed through the fixed pipeline (Q1, Q2, Q4) with the same user messages. Judges were unchanged. Folders in `backend/`:

| Folder | Content |
|---|---|
| `session_exports/` | Baseline, untouched (legacy extraction) |
| `session_exports_baseline_rescored_2026-10-30/` | Baseline replies, new extraction |
| `session_exports_replay_2026-10-30/` | Replay, new extraction. Summary and figures in `res/replay_2026-10-30/` |
| `session_exports_replay_2026-10-30_legacy/` | Replay, legacy extraction (`EVAL_CLAIM_EXTRACTION_MODE=response_only`) |

**Majority Faithfulness:**

| | Legacy extraction | New extraction |
|---|---|---|
| Baseline pipeline | 0.31 (26 turns, 97 claims) | 0.67 (11 turns, 28 claims) |
| Fixed pipeline | **0.55** (22 turns, 71 claims) | **0.85** (18 turns, 40 claims) |

- **System effect, metric held fixed:** +0.24 with legacy extraction, +0.18 with new extraction. This is the honest improvement claim.
- **Metric effect, system held fixed:** +0.30 to +0.36. Report it separately and never mix it with the system effect.
- **Per judge:**

  | Run | GPT-4.1 | Gemini 2.5 Flash | Claude Sonnet 4.5 |
  |---|---|---|---|
  | Fixed pipeline, new extraction | 0.94 | 0.83 | 0.85 |
  | Fixed pipeline, legacy extraction | 0.71 | 0.53 | 0.52 |
- **Judge agreement** (40 claims, new extraction):

  | Pair | Raw | κ | AC1 |
  |---|---|---|---|
  | GPT-4.1 vs Gemini | 0.85 | 0.50 | 0.79 |
  | GPT-4.1 vs Claude | 0.88 | 0.55 | 0.83 |
  | Gemini vs Claude | 0.97 | 0.93 | 0.96 |
- **It is not just saying less.**
  - Turns with context that gave at least one non-restated factual claim: 18 of 32 in the fixed pipeline, against 11 of 38 for the baseline under the same extraction.
  - Scored turns rose from 11 to 18 under the new extraction.
  - Replies cite documents by name.
- **Per family** (new extraction):

  | Family | Baseline | Fixed |
  |---|---|---|
  | Wall lift | 0.87 (n=5) | 0.96 (n=7) |
  | Sheathing | 0.50 (n=4) | 0.80 (n=5) |
  | Cleanup | 1.00 (n=1) | 0.83 (n=3) |
  | Formwork | — (n=0) | 0.50 (n=2) |
  | Interior partitions (saw cutting) | 0.00 (n=1) | 1.00 (n=1) |

  Coverage of formwork and saw cutting is still thin.
- **Retrieval proxy:** 0.21 → 0.19. Turns with context: 38 → 32. The fixes did not target ranking. With full chunks the gate rejects more irrelevant IBC text. Q5 (retrieval on task, materials and hazard turns only) is untried.
- **Answer Relevance:** unchanged at 0.99–1.00.
- **Misaligned turns:** 15 of 90, 12 of them at turn 2. There the new assistant asked about task progress where the old one asked about the crew, or vice versa (chat temperature 0.7), so the stored answer fits the other question. Excluding them: Faithfulness 0.83 (new) and 0.54 (legacy), retrieval proxy 0.21, Answer Relevance 1.00. The conclusions don't change.
- **Caveats:** n is small (18 scored turns, 40 claims); there was one replay per session, so no run-to-run variance; users are simulated (§0).
- **Cost:** about US$1.50 on OpenRouter for three evaluation passes. OpenAI spend for the replay was not measured.

### Chat-model candidates (pilot, 2026-10-30)

Prices are from OpenRouter, per million tokens (input / output). Pilot: two real turns, one with OSHA context and one saw-hazard turn without context.

| Model | Price | API notes | Context turn | No-context turn |
|---|---|---|---|---|
| `gpt-4o` (current) | $2.50 / $10 | — | cites fact sheet | **adds generic advice** (breaks rule) |
| `gpt-4.1` | $2.00 / $8 | drop-in | cites | compliant |
| `gpt-5.4-mini` | $0.75 / $4.50 | no `max_tokens` | cites (two points) | compliant |
| `gpt-5.6-terra` | $2.00 / $12 | no `temperature`/`max_tokens`; `reasoning_effort="none"` | cites, concise | compliant |
| `gpt-5.6-luna` | $0.20 / $1.20 | same as terra | cites (2 of 2 runs) | compliant |

- **Recommended:** `gpt-5.6-terra` (strong, about the same price as gpt-4o) and `gpt-5.6-luna` (about 12× cheaper).
- **Avoid `gpt-4.1`:** it is also a judge, so self-preference bias is possible.
- **Same retrieval for every model:** for a clean comparison, reuse the gpt-4o replay's retrieval snapshots so every chat model sees identical context. The gate stays `gpt-4o`.
- **Caveat:** GPT-5.6 models can't take `temperature=0.7`.

### Evaluation-model candidates (probe, 2026-10-30)

Prices from OpenRouter, per million tokens (input / output). Each judge got one clearly supported and one clearly unsupported claim against real OSHA context, with the current call settings (`temperature=0`, `max_tokens=4`).

| Role | Current | Suggested | Probe result |
|---|---|---|---|
| OpenAI judge | `gpt-4.1` ($2 / $8) | `openai/gpt-5.6-terra` ($2 / $12) | both correct, works as-is |
| Google judge | `gemini-2.5-flash` ($0.30 / $2.50) | `google/gemini-3.8-flash` ($0.83 / $4.12) | reasoning is mandatory: empty answer at `max_tokens=4`. Correct with `max_tokens=1000` and `reasoning.effort="low"` (needs a per-model override) |
| Anthropic judge | `claude-sonnet-4.5` ($3 / $15) | `anthropic/claude-sonnet-5.5` ($2 / $10) | both correct, works as-is |
| Claim splitter | `gpt-4.1-mini` ($0.40 / $1.60) | `openai/gpt-5.6-luna` ($0.20 / $1.20), reasoning off | same claims as gpt-4.1-mini on a real reply |

- **Also probed:**
  - `gemini-4-argon` ($2 / $10) works with the same override but is slower.
  - `claude-haiku-5.5` ($0.10 / $0.50) works as-is and is a budget option.
  - `gemini-3.7-flash` and `gemini-3.5-flash-lite` require reasoning, like 3.8 Flash.
  - `gemini-3.1-flash-lite` returned empty answers.
- **Cost:** the panel's input price moves from $5.30/M to $4.83/M, so a full pass costs about the same as now.
- **Rule:** re-score every result set (baseline and replay, both extraction modes) with the new panel, and keep the old-panel numbers as a sensitivity check.
- **Self-preference:** don't use a GPT-5.6 model as the chat model while `gpt-5.6-terra` is a judge.

### Results: six-judge panel (2026-10-30)

**Panel** (two per family):

| Family | Judges |
|---|---|
| OpenAI | `gpt-4.1-mini`, `gpt-5.6-luna` |
| Google | `gemini-2.5-flash`, `gemini-3.8-flash` |
| Anthropic | `claude-haiku-5.5`, `claude-sonnet-5.5` |

- **Claim splitter:** `gpt-4.1-mini`, unchanged.
- **Reasoning rule:** each judge runs at the lowest reasoning setting it allows.
  - The first pass gave Haiku 32 and Luna 4 empty answers, because reasoning used up the 4-token cap.
  - Now reasoning is off for Luna and Haiku, and low effort with a 1000-token budget for Gemini 3.8 and Sonnet 5.5.
  - The rerun had zero judge errors.
- **Majority** needs at least 4 of 6 votes; a 3-3 tie counts as negative.
- **Data:** all four sets were re-scored in `backend/eval_runs/six_judge_2026-10-30/`. Summaries and figures are in `res/six_judge_2026-10-30/<set>/`.

**Majority Faithfulness:**

| | Legacy extraction | New extraction |
|---|---|---|
| Baseline pipeline | 0.22 (26 turns, 88 claims) | 0.53 (12 turns, 28 claims) |
| Fixed pipeline | **0.47** (21 turns, 72 claims) | **0.85** (18 turns, 40 claims) |

- **System effect:** +0.25 with legacy extraction, +0.32 with new extraction. With three judges it was +0.24 and +0.18, so the improvement holds across both panels.
- **Every judge improves** from baseline to fixed pipeline under both extraction modes:

  | Judge | Legacy: baseline → fixed | New: baseline → fixed |
  |---|---|---|
  | gpt-4.1-mini | 0.40 → 0.53 | 0.69 → 0.87 |
  | gpt-5.6-luna | 0.43 → 0.63 | 0.75 → 0.89 |
  | gemini-2.5-flash | 0.23 → 0.50 | 0.53 → 0.81 |
  | gemini-3.8-flash | 0.12 → 0.31 | 0.29 → 0.60 |
  | claude-haiku-5.5 | 0.42 → 0.49 | 0.78 → 0.85 |
  | claude-sonnet-5.5 | 0.15 → 0.45 | 0.40 → 0.75 |
- **Reasoning judges are the strictest.** Gemini 3.8 Flash and Sonnet 5.5, whose reasoning can't be turned off, score lowest in every set. Report per-judge results, not only the majority.
- **Agreement** across all six judges, by set:

  | Set | Fleiss' κ | Gwet's AC1 |
  |---|---|---|
  | A baseline, legacy | 0.58 | 0.77 |
  | B baseline, new | 0.49 | 0.49 |
  | C replay, new | 0.60 | 0.73 |
  | D replay, legacy | 0.67 | 0.68 |

  Ties: 9 of 88 claims in A, 0 in C.
- **Answer Relevance:** still at the ceiling, 0.98–1.00. Haiku 5.5 and Sonnet 5.5 are the only judges that sometimes say "not relevant".
- **Aligned turns only:** C 0.83, D 0.48. No change in conclusions.
- **Claim sets vary between evaluation runs.** The decomposer re-runs each time: the legacy baseline had 97 claims with the three-judge panel and 88 with six. For a strict panel comparison, decompose once and reuse the claims (not implemented).
- **Cost:** about US$1.80 on OpenRouter for the four sets.

### Results: run-to-run variation (3 replays, six judges, 2026-10-30)

**Setup:** the fixed setup was replayed three times with identical code, prompt (`380c05a2285d`) and index (197 chunks).
- Raw replays: `backend/session_exports_replay_2026-10-30` (r1), `..._r2` and `..._r3`.
- Scored copies: `backend/eval_runs/six_judge_2026-10-30/{C,D}_replay_*_r{2,3}`.
- Replay 3 stopped after 18 sessions when the OpenAI credit ran out. The last 4 sessions were replayed through OpenRouter (`LLM_PROVIDER=openrouter`, chat pinned to OpenAI's endpoint); their exports record `llm_provider: openrouter`.

**Majority Faithfulness:**

| | Baseline replies (1 run) | Fixed setup, runs 1 / 2 / 3 | Mean (SD) |
|---|---|---|---|
| New extraction | 0.53 | 0.85 / 0.71 / 0.71 | **0.75 (0.08)** |
| Legacy extraction | 0.22 | 0.47 / 0.35 / 0.45 | **0.42 (0.06)** |

- **Run 1 was the best of the three.** Report the mean, not 0.85.
- **Improvement over baseline:** +0.22 (new extraction) and +0.20 (legacy). Even the weakest replay beats the baseline, by +0.18 and +0.13.
- **Per judge, new extraction** (mean over runs; baseline → fixed):

  | Judge | Baseline | Fixed (mean) |
  |---|---|---|
  | gpt-4.1-mini | 0.69 | 0.80 |
  | gpt-5.6-luna | 0.75 | 0.84 |
  | gemini-2.5-flash | 0.53 | 0.74 |
  | gemini-3.8-flash | 0.29 | 0.58 |
  | claude-haiku-5.5 | 0.78 | 0.77 |
  | claude-sonnet-5.5 | 0.40 | 0.70 |

  **Haiku 5.5 is the exception.** Its runs (0.72–0.85) straddle its baseline under both extraction modes. The other five judges improve in every run.
- **Scored turns per run:** 13–18 (baseline 12). Claims per run: 28–40.
- **Turns with document-based guidance:** 13–18 of 28–32 turns that retrieved documents (baseline 12 of 38).
- **Retrieval proxy:** 0.17–0.19 (baseline 0.21). Answer Relevance: 0.99–1.00. Misaligned turns: 15–18 of 90.
- **Caveat: the baseline is one generation.** Its replies were produced once in August, so its run-to-run spread can't be measured; only judging and claim splitting are repeated. The fixed setup's spread includes generation.
- **Small sample:** about 15 scored turns per run, so treat per-family numbers as descriptive.
- **Cost:** OpenRouter spend for the day reached about US$6.75. The OpenAI spend for replays 2 and 3 is not visible here.

### Table 1 (final design, in the tracked manuscript)

Judges are grouped by family, with columns for the original system, the revised system (mean ± SD over 3 replays), the change, and each judge's agreement with the panel majority (Cohen's κ over 98 claims). Below them, a panel block gives the majority vote, eligibility, Fleiss' κ / AC1, Answer Relevance (majority and judge range) and the Retrieval Precision Proxy. † marks the judges whose reasoning cannot be disabled.

The original system's per-judge values come from `B_baseline_new` (six judges, new extraction). The revised values come from `C_replay_new` r1–r3. The flat draft below is superseded.

**Why the original Gemini 2.5 Flash scored 0.31** (manuscript data, `1b174c7`):
- Gemini accepted 6 of 23 claims; GPT-4o-mini and Claude 3 Haiku accepted 17 each.
- In 10 claims, Gemini said no while both others said yes. Every one of them either restates the user's report or gives advice that the (often 600-character) passage does not contain. Gemini was right in all 10.
- Asked to explain, GPT-4o-mini justified acceptance through topical overlap ("safeguard people from injury" → "safe stacking is crucial"). It also flipped one verdict once it was allowed to reason.

**The initial replies re-scored with today's six judges** (manuscript data `1b174c7`, scratch re-evaluation 2026-10-30):

| | Majority | Turns / claims | Gemini 2.5 Flash | Judge range |
|---|---|---|---|---|
| As published (3 lenient-majority judges) | 0.74 | 8 / 23 | 0.31 | 0.31–0.77 |
| Six judges, legacy extraction | 0.28 | 11 / 32 | 0.30 | 0.10–0.49 |
| Six judges, new extraction | 0.25 | 4 / 10 (too few) | 0.25 | 0.25–0.75 |

- Gemini 2.5 Flash is unchanged (0.31 → 0.30). The published 0.74 came from the two lenient judges.
- These replies come from a different (edge-case) conversation set. The paired same-input comparison is still 0.53 → 0.75 (new) and 0.22 → 0.42 (legacy).

### Table 1 draft (same three metrics, no new evaluation items)

Fixed setup, mean of 3 replays. Each replay has 22 simulated sessions and 90 turns. Six-judge panel, new claim extraction.

| Judge | Faithfulness | Answer Relevance |
|---|---|---|
| GPT-4.1 mini | 0.80 | 1.00 |
| GPT-5.6 Luna | 0.84 | 0.99 |
| Gemini 2.5 Flash | 0.74 | 1.00 |
| Gemini 3.8 Flash | 0.58 | 1.00 |
| Claude Haiku 5.5 | 0.77 | 0.97 |
| Claude Sonnet 5.5 | 0.70 | 0.94 |
| **Majority vote** | **0.75** (SD 0.08) | **1.00** |

- **Retrieval Precision Proxy@4:** 0.18 (SD 0.01).
- **Eligible for Faithfulness:** 13–18 of 90 turns per run (28–40 claims). Answer Relevance covers all 90 turns.
- **Faithfulness agreement:** Fleiss' κ 0.69, Gwet's AC1 0.75 (mean over runs). These are statistics of the existing metric, and reviewer item 2 asked for them.
- **With legacy claim extraction:** Faithfulness majority 0.42 (SD 0.06), 19–22 eligible turns, 68–72 claims. Answer Relevance and the proxy are the same.

Reproduce:

```powershell
cd backend
python local_replay_session_exports.py --out session_exports_replay_2026-10-30
python eval_exports.py --dir session_exports_replay_2026-10-30
python summarize.py --dir session_exports_replay_2026-10-30 --result-dir ..\res\replay_2026-10-30
```

Run Q1–Q3 (+Q4) together as one pipeline change. Regenerate the same scenarios once (E2b) and compare against `25dcf9e` as the baseline.

---

## E1. Inter-judge agreement (item 2). No rerun needed.

Computed from the saved votes in the 22 current exports:

| Metric | Pair | Raw | Cohen's κ | PABAK | Gwet's AC1 |
|---|---|---|---|---|---|
| Faithfulness (97 claims) | GPT-4.1 vs Gemini 2.5 Flash | 0.82 | 0.53 | 0.65 | 0.73 |
| | GPT-4.1 vs Claude Sonnet 4.5 | 0.90 | 0.75 | 0.79 | 0.83 |
| | Gemini 2.5 Flash vs Claude Sonnet 4.5 | 0.91 | 0.70 | 0.81 | 0.87 |
| Answer Relevance (90 turns) | GPT-4.1 vs Gemini 2.5 Flash | 0.98 | 0.00 | 0.96 | 0.98 |
| | GPT-4.1 vs Claude Sonnet 4.5 | 0.94 | 0.00 | 0.89 | 0.94 |
| | Gemini 2.5 Flash vs Claude Sonnet 4.5 | 0.92 | −0.03 | 0.84 | 0.92 |

All three judges voted the same way on 79 of 97 claims and on 83 of 90 turns.

- **Faithfulness:** report κ together with AC1. Gemini is the strictest judge and has the lowest agreement. That pattern is the reviewer's concern, so state it directly.
- **Answer Relevance:** don't report κ alone. GPT-4.1 voted "yes" on all 90 turns, and κ is 0 by construction when one judge never varies. Report the "no" votes instead (Gemini 2, Claude 5, out of 270), plus PABAK or AC1. State the ceiling effect.
- Rerun this table after any of E2–E6 changes the dataset.

---

## E2. Faithfulness (item 7, and Fan's comment on item 2)

### Diagnosis from current exports

- 75 of 97 claims are majority-unsupported.
- **Restated user input.** About half of the unsupported claims mostly repeat what the user said. Examples: "Workforce: Crew Size: 4; Roles: workers, supervisor." and "Eye protection was used." Regulation text can never support these. This estimate is a rough word-overlap heuristic, not a labeled count.
  - Cause: `DECOMPOSE_CLAIMS_PROMPT` (`backend/evaluator.py:200`) tells the model to skip "restatements of what the user just said". But it passes only the assistant response, so the model cannot know what the user said.
  - End-of-session recap turns (turn 3–4, "Let me summarize your report...") add many such claims.
- **Advice not in the retrieved passages.** The rest are mostly general safety advice, such as "Keeping hands clear of the cut path is crucial." These are real grounding failures. The chat prompt (`backend/conversation_manager.py`, `SYSTEM_PROMPT`) says to "weave in" information from the reference documents, but never forbids advice that has no source.
- **Two blind spots:**
  - 52 of 90 turns retrieved no context, so they are never scored. A keyword check flags at most 10 of these as containing safety wording, and most of those are praise rather than advice.
  - A decomposition parse failure returns `[]` and is counted as `no_claims`, not `judge_error` (`evaluator.py:269-272`).
- **What-if** (word-overlap heuristic): dropping the user-echo claims would raise majority Faithfulness only from 0.31 to about 0.35. **Superseded:** the actual LLM extraction (E2a) drops many more claims. It raises the same baseline replies to 0.67, but over 11 turns instead of 26. See "Results: full replay" below.

### E2a. Metric fix (evaluation-only rerun)

Changes in `backend/evaluator.py` and `backend/eval_exports.py`:

1. Pass the turn's `user_message` and the earlier user turns into `DECOMPOSE_CLAIMS_PROMPT`. Exclude statements that only restate user-provided facts or recap the report.
2. Make decomposition parse failures raise, so they are recorded as `judge_error`.
3. Bump the evaluation config so exports record which claim-extraction version was used.

Run: `eval_exports.py --dir <copy>` on a **copy** of the chosen export set (it rewrites files in place), then `summarize.py`.

Cost: about 26 decompositions, 3 × ~100 claim checks and 3 × 90 relevance checks, so about 600 short OpenRouter calls. Estimated under US$1 per pass. The active key has about US$44 of account credit left.

Paper: report both the original and the revised metric, and state that the revision was made after inspecting the results.

### E2b. Grounding ablation (new conversations)

Purpose: a real improvement, and a before/after experiment that answers item 7 directly.

1. Add a grounding rule to `SYSTEM_PROMPT`. Give safety guidance only when it is stated in the reference documents, and name the document. If no document applies, acknowledge what the user said and move on without general advice. Keep the edit short (`AGENTS.md`).
2. Replay the **same scenarios** under both prompts, the current one and the grounded one. Use the same simulated user and seeds, with 3 replays per condition, because the chat temperature is 0.7.
3. Primary outcome: majority Faithfulness (E2a version). Secondary outcomes:
   - claims per turn and the share of turns that give safety guidance. Without these, a prompt that simply says less would look like an improvement.
   - Answer Relevance, to check the conversation still flows.
   - report completeness (E3).

Prerequisites:
- E5 (saving scenarios and logging gate failures).
- Run the replays into new folders. `local_regen_session_exports.py` seeds from `--dir` and overwrites those files.

Cost: about 22 sessions × 3 replays × 2 conditions = 132 sessions on the OpenAI key (gpt-4o chat, gate and extraction; gpt-4o-mini user). Estimated at a few US$ per condition. The last full regeneration of 22 sessions took about 12 minutes. Evaluation adds about US$1 per 22 sessions on OpenRouter.

---

## E3. Report accuracy and completeness (item 3). No new conversations.

`report_data` is saved in every export, so this runs on existing data. The current `completion` = 1.0 only means all five fields are non-empty. It says nothing about content.

For each session × field (22 × 5 = 110 items), compare the report field against what the user actually said in the conversation:

- **Completeness:** share of user-stated facts for that field that appear in the report.
- **Correctness:** share of report statements that the user actually said. Flag invented details.
- **Misplacement:** a fact that appears under the wrong field, such as PPE listed under Equipment. The reviewer saw this in Figure 4.

Method: two annotators label all 110 items, then agree on the disagreements; report agreement. An LLM-judge version can be added as a secondary check, but human labels are the primary result for this item.

**Automated screen (2026-10-30), no API calls.** Covers 88 final reports: the baseline plus the 3 replays, all from identical user messages.

| Check | Result |
|---|---|
| Non-empty fields | 439 of 440. The one empty field is correct: that user never gave materials. |
| Report words found in the user's own messages | 97–98%. The exceptions are normalized abbreviations from the typo-heavy scenario ("3 stdts" → "3 students", "sqr" → "square"). No invented details found. |
| Misplacement | 2 sessions per run list "gloves" under Equipment instead of Hazard/PPE; the user listed gloves among the tools. In session f2f66277, 2 of 3 runs put the task description ("Installing exterior wall panels") under Materials although the user gave no materials; run 3 left it empty. About 3 of 110 fields per run. |
| Consistency across the 3 runs (word overlap) | Equipment 1.00, Workforce 0.95, Materials 0.93, Task 0.82, Hazard 0.82 |
| Incompleteness | Task Type sometimes keeps only one of two task statements the user made (session 4337da8f), because of the non-empty-overwrite merge rule |

- **Caveat:** these are word-overlap heuristics on simulated users who answer cleanly. They screen the reports; they are not an accuracy measurement.
- **To get an accuracy number:** manually label the 110 fields of one run (22 sessions × 5 fields) against the transcript.

Also identify which session Figure 4 came from. The regeneration script never generates the PDF, so Figure 4 cannot come from the current synthetic exports.

---

## E4. Safety correctness (item 8). Expert review.

Faithfulness checks support from the retrieved passages, not whether the advice is correct. That gap is the reviewer's point.

- **Sample:**
  - all assistant safety statements, about 100 (the claims from E2a plus safety advice from turns without context).
  - every Analysis & Recommendations item, once E5 saves them.
- **Rubric per statement:**
  - correct / partly correct / incorrect.
  - complete for the hazard described (yes/no).
  - potential for harm if followed (none / minor / serious).
  - consistent with the cited source (yes/no/no source).
- **Raters:** two people with construction safety training. Report agreement and the count of serious-harm items. Report the count even if it is zero.
- **If no experts are available before resubmission:** say so in Limitations and propose this design as future work. Do not substitute LLM judges and call it a correctness check.

---

## E5. Logging fixes (prerequisites for E2b and E4)

1. **Gate failures** (`backend/rag_engine.py:291-292`): record a per-candidate error flag in the retrieval snapshot instead of silently treating errors as "not relevant". Add it as a new field so the `eval_exports.py` snapshot contract is preserved. Report the counts. They bias the retrieval proxy downward.
2. **Decomposition parse failures:** see E2a item 2.
3. **Save the scenario per synthetic session.** Store the scenario bundle (the intended facts) in the regeneration manifest or as an extra export field. This makes replays reproducible and gives E3 a reference for synthetic data. Right now it isn't saved, and it can't be rebuilt because each regeneration seeded from the previous one.
4. **Save the narrative summary and Analysis & Recommendations** with the export when the PDF is generated (`backend/app.py:83-84`, `backend/sessions.py`). Without this, item 5 and the analysis part of E4 cannot be evaluated offline. The regeneration script should call `get_report_analysis` too.
5. **Record the git commit and prompt versions** in `collection_config` so each result set can be traced.

---

## E6. Sample size (item 6)

- **Option A:** report the participant count, sessions, turns, eligible turns and claims separately. Re-run E1–E4 on participant data.
- **Option B:** the synthetic set can be enlarged cheaply, but more synthetic sessions do not answer a concern about too few students. Present the synthetic study as a controlled feasibility test. Keep "larger user study" in Future Work.
- **Either way:** the published 0.74 faithfulness rests on only 8 eligible turns and 23 claims. Any new number must state its n.

## E7. Optional: Answer Relevance sensitivity

The prompt explicitly forgives the assistant's trailing field-pivot question, which makes the metric lenient. An evaluation-only rerun with that exemption removed would show how much of the 1.00 comes from that leniency. It costs about 270 calls. Run it only if there is space to report it.

---

## Literature support

A research agent collected these citations and checked them against ACL Anthology, arXiv, Crossref, publisher pages or PubMed. **[UNVERIFIED]** marks what could only be seen at abstract level. Confirm each DOI before it goes into the paper, especially the 2025–2026 papers.

**§0 Option B, and simulated users in general**
- Balog & Zhai (2024), *User Simulation for Evaluating Information Access Systems*, Found. Trends IR 18(1–2). DOI 10.1561/1500000098. Simulation-based evaluation is an established method.
- Zhou et al. (2026), *Mind the Sim2Real Gap in User Simulation for Agentic Tasks*, COLM 2026, arXiv 2603.11245. They compared 31 LLM simulators with 451 real users. Simulators are overly cooperative and stylistically uniform, which inflates success.
- Ivey et al., *Real or Robotic?*, arXiv 2409.08330: simulated users diverge from human dialogue in style and content.
- What to disclose: the simulator model and prompt, the scenario scripts, and that results are an upper bound or stress test, not field performance.

**E1 agreement**
- Feinstein & Cicchetti (1990), J Clin Epidemiol 43(6), DOI 10.1016/0895-4356(90)90158-L: the kappa paradox.
- Byrt, Bishop & Carlin (1993), J Clin Epidemiol 46(5), DOI 10.1016/0895-4356(93)90018-V: PABAK.
- Gwet (2008), Br J Math Stat Psychol 61(1), DOI 10.1348/000711006X126600: AC1.
- Med-PaLM 2 (Singhal et al., Nat Med 2025, DOI 10.1038/s41591-024-03423-7) used Randolph's free-marginal κ "given the low baseline positive rate." That is a direct precedent for a prevalence-robust coefficient.
- Thakur et al. (2025), *Judging the Judges*, GEM² @ ACL 2025, arXiv 2406.12624: percent agreement alone is uninformative.
- Design point to state: GPT-4.1 never voted "not relevant". So a turn is majority-irrelevant only when Gemini **and** Claude both say no, which makes the majority a lenient AND rule.

**E2a claim extraction**
- RAGAS (Es et al. 2024, EACL Demos, DOI 10.18653/v1/2024.eacl-demo.16) extracts statements from every sentence of the answer. It has no rule for restated user input.
- MTRAG (Katsis et al. 2025, TACL 13, arXiv 2501.03468) defines faithfulness to "the passages or earlier turns". That is precedent for counting user-provided facts as supported, or excluding them.
- TruLens groundedness filters trivial statements by default. VeriScore (Song et al. 2024, Findings of EMNLP, DOI 10.18653/v1/2024.findings-emnlp.552) and DialFact (Gupta et al. 2022, ACL) extract only verifiable claims.
- Counter-view: AIS (Rashkin et al. 2023, Computational Linguistics 49(4)) and FaithDial (Dziri et al. 2022, TACL) count only the knowledge source as support.
- So report a **strict** score (all claims against passages) and a **conversational** score (user-provided facts excluded) side by side.

**E2b grounding ablation**
- Zhou et al. (2023), *Context-faithful Prompting for LLMs*, Findings of EMNLP, arXiv 2303.11315: prompt-only changes improve context faithfulness.
- ALCE (Gao et al. 2023, EMNLP, DOI 10.18653/v1/2023.emnlp-main.398): even strong models lack full citation support about half the time.
- Self-RAG (Asai et al. 2024, ICLR) and Trust-Align (Song et al. 2025, ICLR, arXiv 2409.11242) get larger gains with training. Trust-Align finds prompting alone insufficient.
- So present the prompt change as a lightweight mitigation with a before/after comparison, not a guarantee.

**E3 report accuracy**
- Rastogi et al. (2020), Schema-Guided Dialogue, AAAI 34(05), DOI 10.1609/aaai.v34i05.6394: slot accuracy and joint goal accuracy.
- Kim et al. (2022), ACL, arXiv 2203.03123: score only fields that are non-empty in the gold report, or empty slots inflate accuracy.
- Asgari et al. (2025), npj Digit Med 8:274, DOI 10.1038/s41746-025-01670-7: hallucination = unsupported by the source, omission = missed details, each graded major or minor.
- Mapping: correctness = field precision, completeness = field recall, plus an all-fields-correct rate.

**E4 expert safety review**
- Singhal et al. (2023), Nature 620:172–180, DOI 10.1038/s41586-023-06291-2: rated correctness, missing content, and extent and likelihood of harm.
- Med-PaLM 2: a triple-rated subset with Randolph's κ.
- Zakka et al. (2024), Almanac, NEJM AI 1(2), DOI 10.1056/AIoa2300068: RAG answers rated by clinicians for factuality, completeness and safety.
- Uhm et al. (2025), Automation in Construction 170:105926, DOI 10.1016/j.autcon.2024.105926: closest construction precedent, with safety experts and workers as raters. **[UNVERIFIED]** exact rubric and agreement reporting (the full text is paywalled).
- Typical scale in this literature: 100–300 items and 2–10 experts. Triple-rate a subset and report agreement.

---

## Rerun protocol

- **Never run evaluations or regenerations on `backend/session_exports/` in place.** Copy the set to a new, dated folder first. Keep the `25dcf9e` set as the baseline.
- **Do not overwrite `res/`.** Write each summary under a run-specific name.
- **Pin the judge models** (`backend/models.yaml`). Record the date of each run, since OpenRouter routing can change.
- **One change per run,** so each difference can be attributed: metric fix (E2a), then prompt fix (E2b).
- **Check the budget first.** Check OpenRouter credit before each run. If credit runs out mid-run, every remaining turn is silently saved as `judge_error`.

## Suggested order

1. §0 dataset decision.
2. E1 (no cost). Gives the agreement section for item 2 immediately.
3. E5 code fixes.
4. E2a on the chosen set.
5. E3 annotation, which can run alongside E2a.
6. E2b ablation.
7. E4 expert review, if feasible.
8. Regenerate Table 1, then update `REVISION.md` §1 and §3.

## Decisions needed from the authors

- Option A or B in §0. Do participant exports exist?
- Is a metric revision acceptable if it is disclosed (E2a)?
- Is the E2b system change in scope for this revision, or future work?
- Are two annotators available for E3, and two safety experts for E4?
