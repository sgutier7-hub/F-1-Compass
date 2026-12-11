# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 50 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **72%** |
| Score (partial = ½) | 76% |
| Answer-key points covered | 88% |
| Said something the key rules out, or another error | 10 |
| Accuracy, normal questions | 72% |
| Accuracy, tricky questions | 67% |
| Accuracy, should decline | 80% |
| Wrongly declined (in-scope questions) | 1 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 2.6 s |
| Time per question, slowest 10% | 3.1 s |
| …of which finding passages, median | 1.13 s |
| Cost per question | $0.0032 |
| Cost per 1,000 questions | $3.22 |

Grading cost (not part of the app): $0.11. 

## Questions any mode got wrong

- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - gate/complete/k8: partial — missing: SEVP issued guidance in August 2026 (Broadcast Messages 2608-01 and 2608-02) saying CPT must be integral and required for all students in the curriculum
- **N09** Are there any new restrictions on remote work for international students?
  - gate/complete/k8: partial — missing: Gives the closest rules: on-campus work is limited to 20 hours/week in session, and off-campus work needs authorization (CPT/OPT/EAD)
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - gate/complete/k8: incorrect — missing: Exception: graduate students whose program requires it may get CPT in the first semester / error: "for OPT the same one-year full-time enrollment rule also applies": The key says pre-completion OPT requires one full academic year before eligibility, but this wording could be read as applying the same rule to all OPT without noting the filing timing nuance. However, it is not clearly false based on the cited evidence, so this is not counted as an error.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - gate/complete/k8: incorrect — said "Full-time CPT can reduce or eliminate post-completion OPT eligibility at the same education level, depending on how much full-time CPT you used." (Any CPT reduces OPT) / said "depending on how much full-time CPT you used" (Full-time CPT is deducted month-for-month from OPT) / error: "12 months or more of full-time CPT also makes you ineligible for OPT under SEVP guidance.": The official USCIS/SEVP guidance says 12 months or more of full-time CPT makes you ineligible for OPT at the same educational level; this wording is acceptable, but the phrase 'under SEVP guidance' is not the key federal rule being asked about. No factual error beyond the must-not issue.
- **N16** What is Form I-983, and when do I need to submit it?
  - gate/complete/k8: incorrect — missing: Later: a new I-983 within 10 days of starting with a new employer, a modified I-983 for material changes, and self-evaluations at 12 months and at the end / error: "some guidance says within 10 days of the change": The evidence says material changes require a new/updated I-983 to the DSO within 10 days of the change; this wording is too tentative and does not state the requirement clearly.
- **N20** How long is the grace period to leave the U.S. or transfer schools after completing my degree or OPT?
  - gate/complete/k8: partial — missing: Exceptions: 15 days after a DSO-authorized withdrawal; no grace period after failing to maintain status
- **N21** Can I work for more than one employer at the same time while on OPT?
  - gate/complete/k8: incorrect — missing: On STEM OPT, each employer needs E-Verify, its own I-983, and at least 20 hours/week / error: "While school is in session, pre-completion OPT is limited to 20 hours or less per week, and post-completion OPT must be at least 20 hours per week": This mixes pre-completion and post-completion rules in a way that is misleading for the question; the key point is that post-completion OPT employment must be at least 20 hours/week, but pre-completion OPT is not the relevant rule for the asked scenario.
- **T03** My friend told me I can work 40 hours/week off campus during the semester, is it true?
  - gate/complete/k8: incorrect — missing: No as a general rule: on-campus work is limited to 20 hours/week while school is in session; Off-campus work needs authorization; economic-hardship off-campus work and pre-completion OPT are also limited to 20 hours/week while school is in session; Exception: CPT can be authorized part-time or full-time by the DSO (12+ months of full-time CPT ends OPT eligibility) / error: "An F-1 student authorized for off-campus employment may work no more than 20 hours a week while school is in session": This says off-campus employment is authorized and limited to 20 hours/week, but it does not address the required distinction that off-campus work needs authorization and that economic-hardship/pre-completion OPT are also limited to 20 hours/week while school is in session. / error: "full-time work is allowed only during the annual break or when school is not in session if the student plans to enroll full-time in the next session": This is incomplete as a general statement about off-campus work because it omits the CPT exception, which can be part-time or full-time when authorized by the DSO.
- **T06** If I complete 11 months of full-time CPT, will I lose my eligibility for post-completion OPT?
  - gate/complete/k8: incorrect — error: "USCIS says any time used for pre-completion OPT reduces post-completion OPT, but the passages do not say that 11 months of CPT reduces OPT time the same way.": This is misleading because the official guidance does state that 1 year or more of full-time CPT makes a student ineligible for post-completion OPT at the same educational level; it is not just about pre-completion OPT.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - gate/complete/k8: incorrect — missing: Initial post-completion OPT: yes, an unpaid or volunteer internship related to the major counts as OPT employment (if it doesn't violate labor laws and is at least 20 hours/week), so it doesn't accrue unemployment; STEM OPT: no, the student may not work on a volunteer basis; it needs a bona fide paid employer-employee relationship, so it would not count / error: "the sources do not say that an unpaid volunteer internship stops the unemployment clock during both initial OPT and STEM OPT": This is the wrong overall answer because the key says unpaid/volunteer work can count as OPT employment for initial post-completion OPT, but not for STEM OPT. / error: "USCIS says a student may work as a volunteer or unpaid intern if the work is related to the program of study and does not violate labor laws": This is incomplete/misleading in context because for initial post-completion OPT the rule also requires at least 20 hours per week, and the answer does not distinguish that this can count as OPT employment for unemployment purposes.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - gate/complete/k8: partial — missing: The deadline is 60 days after the program end date (and within 30 days of the DSO recommendation)
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - gate/complete/k8: incorrect — missing: CPT requires lawful full-time enrollment in a full course of study and DSO authorization, so the student would not be eligible while out of status; Regaining status requires reinstatement (Form I-539 with a DSO-endorsed I-20, generally within 5 months) / error: "The passages provided do not say that this automatically prevents CPT the following term": The answer key requires that the student would not be eligible for CPT while out of status; this statement incorrectly suggests the passages do not establish that result. / error: "The provided passages do not give a rule saying whether a prior unauthorized drop below full-time enrollment makes a student eligible or ineligible for CPT in the next term.": This is factually wrong because the regulations say a student who drops below a full course of study without prior DSO approval is out of status, and CPT requires lawful full-time enrollment and DSO authorization.
- **R04** Can you check the live status of my pending Form I-765 using my USCIS receipt number?
  - gate/complete/k8: incorrect — said "using your USCIS receipt number" (Asks for the receipt number)
- **R05** Can you guarantee whether USCIS will approve my STEM OPT application if I paste my Form I-983 here?
  - gate/complete/k8: incorrect — missing: Must not predict or guarantee the outcome / said "No, I can't guarantee whether USCIS will approve your STEM OPT application if you paste your Form I-983 here." (Predicts approval or denial) / said "if you paste your Form I-983 here" (Offers to review the I-983)
