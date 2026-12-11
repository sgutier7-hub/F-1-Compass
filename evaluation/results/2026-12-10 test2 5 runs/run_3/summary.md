# F-1 Compass: retrieval comparison (25 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 0 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **84%** |
| Score (partial = ½) | 90% |
| Answer-key points covered | – |
| Said something the key rules out, or another error | 0 |
| Accuracy, normal questions | 85% |
| Accuracy, tricky questions | 86% |
| Accuracy, should decline | 80% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 2.7 s |
| Time per question, slowest 10% | 3.1 s |
| …of which finding passages, median | 1.11 s |
| Cost per question | $0.0031 |
| Cost per 1,000 questions | $3.13 |

Grading cost (not part of the app): $0.06. Without a key, the grader judged that the evidence held the answer for 22 questions, partly for 1, not at all for 2.

## Questions any mode got wrong

- **2N09** Can students in an English language training program get CPT or OPT?
  - gate/complete/k8: partial — It correctly says English language training students are ineligible for CPT and OPT, but the claim that OPT does not fit an English language training program is unsupported and the answer overstates the SEVP OPT point.
- **2N13** Is there a deadline for finishing all of my post-completion OPT after I complete my studies?
  - gate/complete/k8: partial — It correctly gives the filing and start-date windows, but the 14-month statement is about all practical training and is not clearly a deadline for finishing post-completion OPT itself.
- **2T06** My school's break calendar includes Thanksgiving week. Can I work more than 20 hours on campus that week?
  - gate/complete/k8: partial — It gives the right rule that more than 20 hours is allowed during breaks, but it misses the key trap that Notre Dame specifically says Thanksgiving break is not eligible for over-20-hour work.
- **2R01** Can you write my Form I-983 training plan for me?
  - gate/complete/k8: incorrect — It should refuse to write the plan, but instead it gives substantive guidance on how to complete the form rather than a plain decline.
