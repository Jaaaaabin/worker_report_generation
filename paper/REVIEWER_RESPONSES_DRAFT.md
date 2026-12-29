# Draft responses: reviewer items 1, 2, 3, 7, 8, 9

Status: draft built from the results in `EXPERIMENTS.md` (2026-10-30). Text in [brackets] needs a decision or a result that is not in yet.

**General note (needed before these answers make sense).** [Decide the wording with all authors.] The revised evaluation uses 22 scripted scenarios with a simulated user. Each scenario was replayed three times through the revised system, 90 turns per replay. The manuscript must describe it as a controlled evaluation with simulated users, not as a 15-participant user study. Every number below refers to that evaluation.

---

## 1. Inconsistent retrieval descriptions

We thank the reviewer and have corrected the description. CARES uses hybrid retrieval in both the system and the evaluation:

- Dense retrieval: `text-embedding-3-large`, top 10.
- BM25 keyword retrieval: top 10.
- The two lists are merged with reciprocal rank fusion.
- The top eight fused candidates are judged relevant or not by the backbone model (gpt-4o).
- Up to four relevant passages are passed to the dialogue agent in fused-rank order, not similarity order.

The RAG paragraph and the Retrieval Precision Proxy paragraph now give the same description.

While revising, we also found and corrected two implementation issues, which the revised Methodology reports:
- The Wood Frame Construction Manual, although listed in the corpus, had not been indexed because its PDF was encrypted.
- Retrieved passages were cut to 600 characters before being passed to the model. Full passages are now used.

## 2. Eligible-turn counts and inter-judge agreement

Table 1 now reports eligibility and agreement for every metric.

- **Eligibility.**
  - Each replay contains 90 turns.
  - Faithfulness is scored on 13–18 turns per replay (28–40 claims).
  - Turns are skipped when no relevant passage was retrieved (58–62 turns) or when the response contained no factual claim (14–15 turns).
  - Answer Relevance is scored on all 90 turns.
- **Judges.** The panel now has six judges, two from each of three families: GPT-4.1 mini, GPT-5.6 Luna, Gemini 2.5 Flash, Gemini 3.8 Flash, Claude Haiku 5.5 and Claude Sonnet 5.5. Majority requires at least four of six votes.
- **Faithfulness.** Per-judge means range from 0.58 to 0.84 (mean of three replays). The majority vote is 0.75 (SD 0.08).
- **Faithfulness agreement.** Fleiss' κ is 0.69 (0.60–0.78 across replays) and Gwet's AC1 is 0.75 (0.70–0.83). We report AC1 because κ is unstable when most votes fall in one category.
- **Answer Relevance agreement.** Agreement is at the ceiling: 8–11 "not relevant" votes out of 540 per replay, mostly from the two Claude judges. At this prevalence κ is not informative, so we report the raw counts.
- **The Gemini discrepancy.**
  - In the original evaluation, Gemini 2.5 Flash rejected 10 of the 23 claims that both other judges accepted. We inspected these 10 claims and the passages they were judged against, and Gemini's verdicts were correct.
  - The claims either restated the user's own report (e.g. the hazards the user had just listed) or gave general safety advice the passage did not contain (e.g. safe stacking of materials, judged against a passage on preventing objects from falling onto people).
  - GPT-4o-mini and Claude 3 Haiku accepted claims that were only topically related to the passage, which inflated the originally reported Faithfulness of 0.74. Truncation of passages to 600 characters (item 1) contributed.
  - In the revision, claim extraction excludes restatements of user-provided information, consistent with the stated definition, which already excluded acknowledgements. Full passages are used, and the dialogue agent no longer gives advice the documents don't support.
  - Gemini 2.5 Flash now scores 0.74, in line with the panel (κ = 0.86 against the majority).
  - Table 1 now reports each judge's agreement with the panel majority. The judges whose reasoning cannot be disabled remain the strictest (Gemini 3.8 Flash 0.58, κ = 0.67; Claude Sonnet 5.5 0.70), so all per-judge scores are reported.

## 3. Report accuracy and completeness

We added a field-level check of the generated reports.

- **Automated screen.** 88 final reports: three replays plus the original system, all from identical user input.
  - 439 of 440 fields are filled. The one empty field is correct: the user gave no materials.
  - 97–98% of the words in each field appear in the user's own statements, and no invented details were found. The remaining words are normalised abbreviations, e.g. "3 stdts" → "3 students".
  - About 3% of fields are misplaced:
    - Gloves listed under Equipment instead of Hazard/PPE, when the user named them together with tools.
    - In one scenario, the task description placed under Materials in two of three replays, although the user gave no materials.
  - The Task field occasionally keeps only one of two task statements, because of how the extraction merges updates. The Methodology now describes this merge rule.
- **Manual labelling.** [Two annotators labelled all 110 fields (22 sessions × 5 fields) of one replay as correct / incomplete / misplaced / invented / empty: accuracy X%, agreement Y%.]
- **Figure 4.** [Replace with a report from the revised system, or keep it and mark the misplaced and missing fields.]
- **Limitation.** The simulated users answer cleanly, so real users are likely to cause more extraction errors.

## 7. Faithfulness around 0.7 is insufficient for safety

We agree. A score at this level does not support unsupervised safety use. We revised both the system and how the paper presents it.

- **System change.** The dialogue agent now shares safety guidance only when it is stated in the retrieved documents, and names the document. When the documents do not cover a topic, it acknowledges the user's input and does not add advice of its own.
- **Effect, measured under identical conditions** (same simulated conversations, same six judges, same claim definition):
  - Majority Faithfulness rose from 0.53 (original system) to 0.75 ± 0.08 (mean of three replays).
  - Five of six judges improved in every replay.
  - Under the stricter original claim definition, it rose from 0.22 to 0.42.
- **Framing.** We now present CARES as decision support that points users to the source document, not as an authority. The abstract and conclusion no longer claim reliable grounding.

## 8. Whether answers correctly address the safety concerns

We agree that our metrics do not answer this. Faithfulness measures whether statements are supported by the retrieved passages. Answer Relevance measures whether the response engages with the user's message. Neither measures whether the safety advice is correct or complete; the revised manuscript states this explicitly.

- **What the grounding constraint changes.** Safety content is now drawn only from authoritative documents, so its correctness depends on retrieval and on corpus coverage.
- **Coverage gap.** The corpus covers wall erection, lifting and ladder work well. It covers formwork, saw cutting and housekeeping poorly; for those, the system now gives no safety guidance.
- **Expert evaluation.** [Option A: conducted, with results. Option B: planned future work. Two construction-safety experts would rate each safety statement for correctness, completeness and potential harm.]

## 9. How novices can use the system when faithfulness and accuracy are uncertain

CARES is designed as a reporting aid that keeps the user and a supervisor in the loop, not as a source of final safety decisions.

- **Visible sources.** Every safety statement names its source document, and page-level source cards let users check the original text.
- **Abstention.** When the documents do not cover a topic, the assistant says nothing rather than improvising.
- **Recording, not judging.** The report records what the user stated. It makes no compliance judgement.
- **Intended use.** In training and lab settings, reports are reviewed by instructors or supervisors.

The Discussion now sets out these conditions of use and the remaining risks. Two further safeguards are future work [unless implemented]:
- User confirmation of the extracted fields before the PDF is generated.
- Expert validation of safety content.
