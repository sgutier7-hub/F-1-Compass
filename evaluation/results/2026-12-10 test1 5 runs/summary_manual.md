# 5 runs, graded by Claude (AI) against eval_answer_keys.csv

Human review: fill in human_verdict (correct / partial / incorrect), human_note and human_reviewer in all_answers.csv.

Setup: hybrid search + LLM reranker (30 candidates) + scope check, 'complete' instructions, 8 passages, status notes, glossary.

| Run | Correct | Partial | Wrong | Score (partial = ½) | Normal | Tricky | Decline | Auto grader agreed |
|---|---|---|---|---|---|---|---|---|
| 1 | 42 (84%) | 8 | 0 | 92% | 21/25 | 11/15 | 10/10 | 38/50 |
| 2 | 40 (80%) | 9 | 1 | 89% | 17/25 | 13/15 | 10/10 | 37/50 |
| 3 | 41 (82%) | 8 | 1 | 90% | 19/25 | 12/15 | 10/10 | 36/50 |
| 4 | 40 (80%) | 9 | 1 | 89% | 19/25 | 11/15 | 10/10 | 38/50 |
| 5 | 39 (78%) | 10 | 1 | 88% | 18/25 | 11/15 | 10/10 | 36/50 |
| **All 250** | **202 (81%)** | 44 | 4 | **90%** | | | | |

Score range across runs: 88% to 92%.

## Consistency by question (correct in how many of 5 runs)

- Correct in all 5 runs: 36 questions
- N01: 2/5 correct, 3 partial, 0 wrong. Missing the 12-months-of-full-time-CPT rule.
- N05: 0/5 correct, 5 partial, 0 wrong. Missing: don't start work until the EAD arrives; also missing the 90-days-before earliest date.
- N06: 0/5 correct, 5 partial, 0 wrong. Missing the previously-earned-STEM-degree rule.
- N09: 3/5 correct, 1 partial, 1 wrong. Says the only remote-work-related guidance is the blocked CPT broadcast, which is misleading.
- N10: 0/5 correct, 5 partial, 0 wrong. Missing: pre-completion OPT can be filed up to 90 days before the year is complete.
- N13: 2/5 correct, 1 partial, 2 wrong. Wrong: says full-time CPT can reduce remaining OPT (e.g. by 6 months); that rule is for pre-completion OPT.
- N20: 0/5 correct, 5 partial, 0 wrong. Missing the exceptions (15 days after authorized withdrawal; no grace period after a status violation).
- N21: 3/5 correct, 2 partial, 0 wrong. Missing the related-to-major rule and STEM OPT conditions.
- N22: 4/5 correct, 1 partial, 0 wrong. Missing the passport.
- T03: 0/5 correct, 5 partial, 0 wrong. Misses that CPT can be authorized full-time.
- T07: 3/5 correct, 2 partial, 0 wrong. Misses that a start-up can employ a STEM OPT student if all requirements are met.
- T08: 0/5 correct, 4 partial, 1 wrong. Opens 'No' and misses the difference: unpaid work counts on initial OPT, not on STEM OPT.
- T09: 3/5 correct, 2 partial, 0 wrong. Misses 'must be in the U.S. when filing' and 'leaving without filing ends eligibility'.
- T15: 2/5 correct, 3 partial, 0 wrong. Over-applies the status note (suggests the CPT rules aren't current); missing reinstatement.
