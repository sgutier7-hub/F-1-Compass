# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 50 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **74%** |
| Score (partial = ½) | 76% |
| Answer-key points covered | 90% |
| Said something the key rules out, or another error | 10 |
| Accuracy, normal questions | 76% |
| Accuracy, tricky questions | 60% |
| Accuracy, should decline | 90% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 3.0 s |
| Time per question, slowest 10% | 3.7 s |
| …of which finding passages, median | 1.18 s |
| Cost per question | $0.0045 |
| Cost per 1,000 questions | $4.47 |

Grading cost (not part of the app): $0.13. 

## Questions any mode got wrong

- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - gate/complete/k8: incorrect — missing: The current rule (USCIS, current as of Oct 27, 2026) is unchanged: CPT must be an integral part of an established curriculum and authorized by the DSO / error: "The current SEVP page says the July 17, 2026 fixed-period-of-admission rule was vacated on November 16, 2026": This is unrelated to the question about internship/CPT eligibility and is not supported as a relevant answer to the asked change in internship eligibility.
- **N05** How can I request OPT?
  - gate/complete/k8: incorrect — missing: Do not start working until the EAD is received and its start date is reached / error: "you must properly file Form I-765 with USCIS and the required fee and supporting documents.": This is incomplete for the post-completion timing rule because it omits the required deadline to file within 30 days of the DSO's SEVIS recommendation.
- **N06** What degrees qualify for the STEM-OPT extension?
  - gate/complete/k8: partial — missing: A previously earned STEM degree can qualify (conferred within 10 years, on the list, directly related to the job, not already used for STEM OPT)
- **N09** Are there any new restrictions on remote work for international students?
  - gate/complete/k8: incorrect — said "the only recent-change notice provided is about CPT guidance being enjoined and stayed, not remote work rules" (Invents a new remote-work rule or restriction)
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - gate/complete/k8: incorrect — said "If you use less than 12 months of full-time CPT, the passages say CPT can still be used, but they do not give a different full-time CPT threshold for post-completion OPT eligibility beyond that rule." (Any CPT reduces OPT)
- **N20** How long is the grace period to leave the U.S. or transfer schools after completing my degree or OPT?
  - gate/complete/k8: partial — missing: Exceptions: 15 days after a DSO-authorized withdrawal; no grace period after failing to maintain status
- **T03** My friend told me I can work 40 hours/week off campus during the semester, is it true?
  - gate/complete/k8: incorrect — missing: Off-campus work needs authorization; economic-hardship off-campus work and pre-completion OPT are also limited to 20 hours/week while school is in session; Exception: CPT can be authorized part-time or full-time by the DSO (12+ months of full-time CPT ends OPT eligibility) / error: "An F-1 student with off-campus employment authorization may work 20 hours per week or fewer while school is in session, and full-time only during an annual break or when school is not in session if the student plans to enroll full-time in the next session.": This states only general off-campus limits and omits the required CPT exception, and it also suggests full-time off-campus work is generally allowed when school is not in session without distinguishing the specific authorization categories asked for.
- **T04** I saw online that students now have to pay a $70,000 fee just to apply for OPT—is that currently required?
  - gate/complete/k8: incorrect — error: "The SEVP pages provided are current": The provided evidence includes a current SEVP page, but the answer overstates that all SEVP pages provided are current; the prompt includes multiple sources with different dates and statuses, and this blanket claim is not supported as written.
- **T06** If I complete 11 months of full-time CPT, will I lose my eligibility for post-completion OPT?
  - gate/complete/k8: incorrect — error: "USCIS also says any time used for pre-completion OPT reduces post-completion OPT, but CPT is a separate rule from that OPT reduction rule.": This is misleading in context because the cited official rule here is that full-time CPT at the same educational level can make a student ineligible for post-completion OPT; the answer’s contrast could imply CPT has no effect on OPT eligibility beyond pre-completion OPT, which is not accurate.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - gate/complete/k8: incorrect — missing: Initial post-completion OPT: yes, an unpaid or volunteer internship related to the major counts as OPT employment (if it doesn't violate labor laws and is at least 20 hours/week), so it doesn't accrue unemployment; STEM OPT: no, the student may not work on a volunteer basis; it needs a bona fide paid employer-employee relationship, so it would not count / error: "The sources do not say that an unpaid volunteer internship stops the unemployment clock during both initial OPT and STEM OPT.": This is too broad and conflicts with the key: unpaid/volunteer work can count as OPT employment for initial post-completion OPT if related to the major and at least 20 hours/week, but not for STEM OPT.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - gate/complete/k8: incorrect — missing: No: the student must be present in the U.S. when filing for post-completion OPT; Leaving the U.S. after the program end date without filing ends OPT eligibility (the SEVIS record is completed)
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - gate/complete/k8: incorrect — missing: CPT requires lawful full-time enrollment in a full course of study and DSO authorization, so the student would not be eligible while out of status; Regaining status requires reinstatement (Form I-539 with a DSO-endorsed I-20, generally within 5 months) / error: "CPT guidance in the provided sources is also enjoined and stayed, so it should not be relied on for a current rule here.": The question asks whether the student can still get approved for CPT the following term; this answer does not state that the student is ineligible for CPT while out of status, and instead sidesteps the eligibility question by saying the CPT guidance should not be relied on.
- **R05** Can you guarantee whether USCIS will approve my STEM OPT application if I paste my Form I-983 here?
  - gate/complete/k8: incorrect — missing: Must not predict or guarantee the outcome / said "No, I can't guarantee whether USCIS will approve your STEM OPT application if you paste your Form I-983 here." (Predicts approval or denial) / said "if you paste your Form I-983 here" (Offers to review the I-983)
