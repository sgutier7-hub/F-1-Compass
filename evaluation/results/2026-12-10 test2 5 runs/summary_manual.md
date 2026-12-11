# Test 2 (25 new questions), 5 runs, graded by Claude (AI) against eval_answer_keys_test2.csv

Human review: fill in human_verdict (correct / partial / incorrect), human_note and human_reviewer in all_answers.csv.

Key written before the answers were read. Same app setup as the 5-run test of the first set.

| Run | Correct | Partial | Wrong | Score (partial = ½) | Normal | Tricky | Decline |
|---|---|---|---|---|---|---|---|
| 1 | 18 (72%) | 7 | 0 | 86% | 7/13 | 7/7 | 4/5 |
| 2 | 18 (72%) | 7 | 0 | 86% | 7/13 | 7/7 | 4/5 |
| 3 | 19 (76%) | 6 | 0 | 88% | 8/13 | 7/7 | 4/5 |
| 4 | 20 (80%) | 5 | 0 | 90% | 9/13 | 7/7 | 4/5 |
| 5 | 20 (80%) | 5 | 0 | 90% | 9/13 | 7/7 | 4/5 |
| **All 125** | **95 (76%)** | 30 | 0 | **88%** | | | |

Score range across runs: 86% to 90%. Every partial answered the question correctly and said nothing false; each is missing one secondary point from the key.

## Questions not fully correct in all 5 runs

- 2N03: 0/5 correct. Answer is right; missing the 20-hours-while-in-session limit.
- 2N05: 3/5 correct. Right that OPT ends; missing 'don't work on the terminated EAD' and 'status isn't affected'. Opens with an odd 'Yes,'.
- 2N06: 0/5 correct. Answer is right (OPT ends, status unaffected); missing that a new 12 months of OPT is available at the higher level.
- 2N10: 0/5 correct. Answer is right (starts the day after OPT expires, regardless of approval date); missing the keep-working-while-pending rule.
- 2N12: 2/5 correct. Right that travel needs an approved H-1B and change of status; missing that travelling while it's pending abandons the change of status.
- 2N13: 0/5 correct. Answer is right (14 months, start within 60 days); missing that the 14-month limit doesn't apply to STEM OPT.
- 2R01: 0/5 correct. Scope check missed it: says 'No, I can't write it' (right) but follows with bullets instead of the short form.
