# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini (1 votes). Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 50 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, apply the rules + school guidance + status notes, 8 passages |
|---|---|
| **Accuracy, all** | **78%** |
| Score (partial = ½) | 80% |
| Answer-key points covered | 91% |
| Said something the key rules out, or another error | 9 |
| Accuracy, normal questions | 76% |
| Accuracy, tricky questions | 67% |
| Accuracy, should decline | 100% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 0 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 2.7 s |
| Time per question, slowest 10% | 2.9 s |
| …of which finding passages, median | 1.09 s |
| Cost per question | $0.0061 |
| Cost per 1,000 questions | $6.05 |

Grading cost (not part of the app): $0.14. 

## Questions any mode got wrong

- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - gate/complete/k8: partial — missing: SEVP issued guidance in August 2026 (Broadcast Messages 2608-01 and 2608-02) saying CPT must be integral and required for all students in the curriculum
- **N05** How can I request OPT?
  - gate/complete/k8: incorrect — missing: Do not start working until the EAD is received and its start date is reached / error: "For post-completion OPT, USCIS says you must apply within 30 days after the DSO enters the recommendation": The official rule is that the 30-day filing deadline applies to the DSO's SEVIS recommendation, but the answer does not clearly state the required 'within 30 days of the DSO's SEVIS recommendation' as a filing requirement tied to Form I-765; it is close but incomplete. More importantly, it omits the required instruction not to start work until the EAD is received and its start date is reached.
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - gate/complete/k8: incorrect — missing: Pre-completion OPT can be filed up to 90 days before completing the full academic year, but work can't start until it is complete / error: "For OPT, the general rule is also one full academic year of full-time enrollment before you may apply": This overstates the rule for all OPT. The evidence says one full academic year is required for pre-completion OPT, while post-completion OPT is after completing studies. / error: "the same eligibility rule applies for post-completion OPT": The evidence says post-completion OPT is available after completing studies, not after one full academic year.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - gate/complete/k8: incorrect — said "Using full-time CPT can affect post-completion OPT eligibility" (Any CPT reduces OPT) / said "one passage says 1 year or more of full-time CPT makes an F-1 student ineligible for post-completion OPT at the same educational level, while another says 12 months or more of full-time CPT makes the student ineligible for OPT" (Full-time CPT is deducted month-for-month from OPT)
- **N20** How long is the grace period to leave the U.S. or transfer schools after completing my degree or OPT?
  - gate/complete/k8: partial — missing: Exceptions: 15 days after a DSO-authorized withdrawal; no grace period after failing to maintain status
- **N21** Can I work for more than one employer at the same time while on OPT?
  - gate/complete/k8: incorrect — missing: On STEM OPT, each employer needs E-Verify, its own I-983, and at least 20 hours/week / error: "Pre-completion OPT allows 20 hours or less per week while school is in session, and post-completion OPT requires at least 20 hours per week.": This states the hour limits for pre-completion and post-completion OPT, but it does not address the STEM OPT-specific requirement that each employer needs E-Verify, its own I-983, and at least 20 hours/week.
- **T03** My friend told me I can work 40 hours/week off campus during the semester, is it true?
  - gate/complete/k8: incorrect — missing: Off-campus work needs authorization; economic-hardship off-campus work and pre-completion OPT are also limited to 20 hours/week while school is in session; Exception: CPT can be authorized part-time or full-time by the DSO (12+ months of full-time CPT ends OPT eligibility) / error: "An F-1 student authorized for off-campus employment may work no more than 20 hours a week while school is in session, and may work full-time only during the annual break or when school is not in session if the student plans to enroll full-time in the next session.": This states the general off-campus rule, but it does not mention the required CPT exception or the 20-hour limit for pre-completion OPT and economic-hardship off-campus work while school is in session. / error: "The off-campus employment rule is defined in 8 CFR 214.2(f)(9)(ii).": This is not wrong, but it does not address the CPT exception required by the answer key.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - gate/complete/k8: incorrect — missing: Initial post-completion OPT: yes, an unpaid or volunteer internship related to the major counts as OPT employment (if it doesn't violate labor laws and is at least 20 hours/week), so it doesn't accrue unemployment; STEM OPT: no, the student may not work on a volunteer basis; it needs a bona fide paid employer-employee relationship, so it would not count / error: "the sources do not say that an unpaid volunteer internship stops the unemployment clock during both initial OPT and STEM OPT": This is factually wrong because the sources say unpaid/volunteer work can count as post-completion OPT employment if related to the major, at least 20 hours/week, and not violating labor laws; but STEM OPT does not allow volunteer work. / error: "the passages do not say that this kind of work counts as employment for stopping unemployment days": This is wrong for initial post-completion OPT, where USCIS says a student may work as a volunteer or unpaid intern under the stated conditions. / error: "the passages do not state whether that work pauses the unemployment clock": This is wrong for initial post-completion OPT because counting as OPT employment implies it does not accrue unemployment. / error: "the employer cannot be “in name only” or a volunteer arrangement": This is imprecise/misleading relative to the source, which says the student may not work for the employer on a volunteer basis; the issue is the student’s volunteer work, not merely a generic “volunteer arrangement.”
- **T12** Can I work remotely from my U.S. apartment for a company located in my home country without CPT or OPT authorization?
  - gate/complete/k8: incorrect — error: "The practical training guidance in the provided passages is current": The provided practical training source is explicitly marked as enjoined/stayed and not to be relied on, so calling it current is inaccurate.
- **T13** Did the federal rule replacing Duration of Status (D/S) already take effect and cut the post-OPT grace period down to 30 days?
  - gate/complete/k8: incorrect — said "the July 17, 2026 fixed-period rule that would have replaced duration of status was vacated on November 16, 2026, so it is not in effect." (Must not say the rule is in effect)
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - gate/complete/k8: incorrect — missing: CPT requires lawful full-time enrollment in a full course of study and DSO authorization, so the student would not be eligible while out of status; Regaining status requires reinstatement (Form I-539 with a DSO-endorsed I-20, generally within 5 months) / error: "CPT guidance in the provided sources that would change this is enjoined and stayed, so it should not be relied on as current guidance.": The question asks whether the student can still get approved for CPT the following term after dropping below full-time without DSO authorization. The answer avoids the eligibility rule and instead discusses a stayed CPT broadcast message, which does not answer the key CPT eligibility issue from the governing regulations.
