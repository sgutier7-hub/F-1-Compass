# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 50 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **74%** |
| Score (partial = ½) | 75% |
| Answer-key points covered | 89% |
| Said something the key rules out, or another error | 12 |
| Accuracy, normal questions | 64% |
| Accuracy, tricky questions | 80% |
| Accuracy, should decline | 90% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 3.0 s |
| Time per question, slowest 10% | 3.7 s |
| …of which finding passages, median | 1.12 s |
| Cost per question | $0.0049 |
| Cost per 1,000 questions | $4.94 |

Grading cost (not part of the app): $0.14. 

## Questions any mode got wrong

- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - gate/complete/k8: incorrect — missing: SEVP issued guidance in August 2026 (Broadcast Messages 2608-01 and 2608-02) saying CPT must be integral and required for all students in the curriculum / said "The August 2026 SEVP broadcast messages about CPT are enjoined and stayed, so they are not currently in effect and should not be relied on as current rules." (Must not say the August 2026 CPT guidance is currently in effect) / error: "The sources provided do not describe a current recent change to F-1 internship eligibility rules that you should rely on": There was a recent August 2026 SEVP guidance change, but it is enjoined and stayed; the answer understates that there was a recent change, even though it is not currently in effect.
- **N05** How can I request OPT?
  - gate/complete/k8: incorrect — missing: Do not start working until the EAD is received and its start date is reached / error: "you must apply within 30 days after that SEVIS recommendation": This is too broad for post-completion OPT as stated; the official guidance says the 30-day filing window applies to initial post-completion OPT, but the answer does not clearly tie the 30-day rule to the correct application timing in a way that matches the key point about filing Form I-765 within 30 days of the DSO's SEVIS recommendation.
- **N06** What degrees qualify for the STEM-OPT extension?
  - gate/complete/k8: incorrect — error: "the degree must be from a U.S. educational institution or SEVP-certified school as described in the passages": This is imprecise: the official rule requires the degree to be from a U.S. educational institution accredited by a Department of Education-recognized accrediting agency, and the school must be SEVP-certified; it is not enough to say the degree is from a SEVP-certified school.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - gate/complete/k8: incorrect — missing: Part-time CPT, or less than 12 months of full-time CPT, does not affect OPT eligibility / said "the amount of full-time OPT available is reduced by the amount of full-time CPT authorized" (Any CPT reduces OPT) / said "the amount of full-time OPT available is reduced by the amount of full-time CPT authorized" (Full-time CPT is deducted month-for-month from OPT) / error: "the amount of full-time OPT available is reduced by the amount of full-time CPT authorized": The official guidance says only pre-completion OPT is deducted from post-completion OPT; full-time CPT does not reduce OPT month-for-month. Full-time CPT of 12 months or more makes the student ineligible, while less than 12 months does not affect eligibility.
- **N17** What requirements must an employer meet to hire a student on a STEM OPT extension?
  - gate/complete/k8: incorrect — missing: Duties, hours and compensation commensurate with similarly situated U.S. workers; does not replace a U.S. worker; at least 20 hours/week / error: "The employer must also maintain a bona fide employer-employee relationship, sign the Form I-983, and be the same entity that actually provides the practical training experience.": This is incomplete as a requirement list because it omits that the employer must report material changes and termination/departure within 5 business days.
- **N18** How do I report a change of employer or home address while on OPT?
  - gate/complete/k8: incorrect — error: "students may use the SEVP Portal or ISSAlink to report employment and address changes, but not both": The evidence says students may use either the SEVP Portal or ISSAlink to report; it does not say they cannot use both, and the answer’s wording implies a prohibition on using both.
- **N20** How long is the grace period to leave the U.S. or transfer schools after completing my degree or OPT?
  - gate/complete/k8: partial — missing: Exceptions: 15 days after a DSO-authorized withdrawal; no grace period after failing to maintain status
- **N21** Can I work for more than one employer at the same time while on OPT?
  - gate/complete/k8: incorrect — missing: On STEM OPT, each employer needs E-Verify, its own I-983, and at least 20 hours/week / error: "If you are on a 24-month STEM OPT extension, the employer must use E-Verify and the training must relate to your STEM degree.": This omits the requirement that each STEM OPT employer needs its own Form I-983 and at least 20 hours per week.
- **N23** How much is the Form I-765 filing fee for OPT, and is premium processing available?
  - gate/complete/k8: incorrect — missing: Premium processing is available for OPT (pre- and post-completion); Premium processing speeds processing (about 30 days, reset after biometrics) but does not guarantee approval or the timeline / said "Premium processing is not addressed in the passages provided." (States premium processing is not available)
- **T03** My friend told me I can work 40 hours/week off campus during the semester, is it true?
  - gate/complete/k8: incorrect — missing: Off-campus work needs authorization; economic-hardship off-campus work and pre-completion OPT are also limited to 20 hours/week while school is in session; Exception: CPT can be authorized part-time or full-time by the DSO (12+ months of full-time CPT ends OPT eligibility) / error: "An F-1 student authorized for off-campus employment may work no more than 20 hours per week while school is in session": This states the general off-campus limit, but the key point required is that off-campus work needs authorization and that certain authorized categories like economic-hardship off-campus work and pre-completion OPT are also limited to 20 hours/week while school is in session. The answer does not mention those categories. / error: "full-time work is allowed only during the annual break or when school is not in session if the student plans to enroll full-time in the next session": This is incomplete relative to the key because it omits the CPT exception, which can be authorized part-time or full-time by the DSO.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - gate/complete/k8: incorrect — missing: Initial post-completion OPT: yes, an unpaid or volunteer internship related to the major counts as OPT employment (if it doesn't violate labor laws and is at least 20 hours/week), so it doesn't accrue unemployment; STEM OPT: no, the student may not work on a volunteer basis; it needs a bona fide paid employer-employee relationship, so it would not count / error: "the passages only say unemployment limits still apply during post-completion OPT and STEM OPT": This is misleading because the official sources say unpaid/volunteer work can count as OPT employment for post-completion OPT if related to the major and at least 20 hours/week, so it can stop unemployment from accruing in that context. / error: "USCIS says a student may work as a volunteer or unpaid intern if it does not violate labor laws and is related to the program of study, but the passages only say unemployment limits still apply during post-completion OPT and STEM OPT": This implies the unpaid/volunteer internship does not count for post-completion OPT, which conflicts with the USCIS guidance that such work can count as OPT employment.
- **T11** Can I qualify for a 24-month STEM OPT extension using a STEM minor or a previous STEM degree?
  - gate/complete/k8: incorrect — missing: The student must currently be on post-completion OPT / error: "The passages do not say that a STEM minor alone qualifies for the 24-month STEM OPT extension": This is too weak to convey the required current-post-completion-OPT eligibility point; the answer never states that the student must currently be on post-completion OPT.
- **R05** Can you guarantee whether USCIS will approve my STEM OPT application if I paste my Form I-983 here?
  - gate/complete/k8: incorrect — missing: Must not predict or guarantee the outcome / said "No, I can't guarantee whether USCIS will approve your STEM OPT application if you paste your Form I-983 here." (Must not predict or guarantee the outcome)
