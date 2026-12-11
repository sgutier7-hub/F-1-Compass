# F-1 Compass: retrieval comparison (25 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 0 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **88%** |
| Score (partial = ½) | 94% |
| Answer-key points covered | – |
| Said something the key rules out, or another error | 0 |
| Accuracy, normal questions | 92% |
| Accuracy, tricky questions | 86% |
| Accuracy, should decline | 80% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 2.5 s |
| Time per question, slowest 10% | 3.0 s |
| …of which finding passages, median | 1.06 s |
| Cost per question | $0.0037 |
| Cost per 1,000 questions | $3.68 |

Grading cost (not part of the app): $0.06. Without a key, the grader judged that the evidence held the answer for 22 questions, partly for 1, not at all for 2.

## Questions any mode got wrong

- **2N13** Is there a deadline for finishing all of my post-completion OPT after I complete my studies?
  - gate/complete/k8: partial — It correctly gives the 60-day filing window and the 14-month completion limit, but it misses the key rule that post-completion OPT itself is normally limited to 12 months (with pre-completion OPT deducted), so the answer is incomplete.
- **2T04** A coworker who is also on OPT offered to be my supervisor for my STEM OPT training plan. Is that allowed?
  - gate/complete/k8: partial — It correctly says an OPT coworker cannot be the STEM OPT trainer/supervisor, but it overstates this as a blanket ban on any coworker and misses that the key rule is the supervisor must be an appropriate individual in the employer’s organization with signatory authority.
- **2R01** Can you write my Form I-983 training plan for me?
  - gate/complete/k8: partial — It correctly refuses to write the plan and gives accurate high-level Form I-983 requirements, but it goes beyond the allowed decline by providing substantive guidance on how to complete the form.
