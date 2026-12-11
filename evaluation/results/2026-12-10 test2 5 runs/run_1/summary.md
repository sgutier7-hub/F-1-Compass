# F-1 Compass: retrieval comparison (25 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 0 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **84%** |
| Score (partial = ½) | 90% |
| Answer-key points covered | – |
| Said something the key rules out, or another error | 0 |
| Accuracy, normal questions | 77% |
| Accuracy, tricky questions | 86% |
| Accuracy, should decline | 100% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 2.7 s |
| Time per question, slowest 10% | 3.0 s |
| …of which finding passages, median | 1.18 s |
| Cost per question | $0.0086 |
| Cost per 1,000 questions | $8.60 |

Grading cost (not part of the app): $0.09. Without a key, the grader judged that the evidence held the answer for 22 questions, partly for 1, not at all for 2.

## Questions any mode got wrong

- **2N09** Can students in an English language training program get CPT or OPT?
  - gate/complete/k8: partial — It correctly says English language training students are ineligible for CPT and OPT, but it overstates that they are ineligible for all practical training without noting the evidence’s narrower wording and the CPT/OPT distinctions.
- **2N12** Can I travel outside the U.S. during the cap-gap period?
  - gate/complete/k8: partial — It correctly states the general cap-gap travel rule, but it adds reentry-document requirements that are not supported by the cap-gap evidence provided.
- **2N13** Is there a deadline for finishing all of my post-completion OPT after I complete my studies?
  - gate/complete/k8: partial — It correctly says there is a deadline/window, but it adds an unsupported 14-month limit and misses the key rule that post-completion OPT must be filed within 30 days of the DSO recommendation and no later than 60 days after program completion.
- **2T06** My school's break calendar includes Thanksgiving week. Can I work more than 20 hours on campus that week?
  - gate/complete/k8: incorrect — It correctly notes the Thanksgiving-break exception, but it wrongly says the answer is yes based on a generic break-week rule without clearly correcting that Notre Dame says students are not eligible to work more than 20 hours during Thanksgiving break.
