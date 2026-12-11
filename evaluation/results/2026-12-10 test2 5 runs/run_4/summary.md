# F-1 Compass: retrieval comparison (25 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 0 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **88%** |
| Score (partial = ½) | 94% |
| Answer-key points covered | – |
| Said something the key rules out, or another error | 0 |
| Accuracy, normal questions | 85% |
| Accuracy, tricky questions | 86% |
| Accuracy, should decline | 100% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 2.7 s |
| Time per question, slowest 10% | 3.2 s |
| …of which finding passages, median | 1.14 s |
| Cost per question | $0.0030 |
| Cost per 1,000 questions | $3.02 |

Grading cost (not part of the app): $0.06. Without a key, the grader judged that the evidence held the answer for 22 questions, partly for 1, not at all for 2.

## Questions any mode got wrong

- **2N09** Can students in an English language training program get CPT or OPT?
  - gate/complete/k8: partial — It correctly says English language training students are ineligible for CPT and OPT, but it overstates that they are ineligible for all practical training without noting the evidence’s specific CPT/OPT eligibility rules.
- **2N13** Is there a deadline for finishing all of my post-completion OPT after I complete my studies?
  - gate/complete/k8: partial — It correctly says there is a deadline and gives the main filing window, but it misses the specific rule that post-completion OPT must be completed within 14 months after completion of study.
- **2T06** My school's break calendar includes Thanksgiving week. Can I work more than 20 hours on campus that week?
  - gate/complete/k8: partial — It correctly says Thanksgiving break is a special exception at Notre Dame, but it leaves the answer conditional instead of clearly saying you cannot work more than 20 hours during Thanksgiving break under the provided guidance.
