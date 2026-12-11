# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini. Accuracy = share graded correct; score counts partial as half. Graded against the answer key for 50 questions: correct = every key point and nothing wrong; partial = at least half and nothing wrong.

| | Hybrid + LLM reranker + scope check, helpful no + apply the rules, 8 passages |
|---|---|
| **Accuracy, all** | **62%** |
| Score (partial = ½) | 64% |
| Answer-key points covered | 82% |
| Said something the key rules out, or another error | 17 |
| Accuracy, normal questions | 60% |
| Accuracy, tricky questions | 60% |
| Accuracy, should decline | 70% |
| Wrongly declined (in-scope questions) | 0 |
| Answered when it should decline | 1 |
| In-scope questions the scope check sent away | 0 |
| Time per question, median | 3.7 s |
| Time per question, slowest 10% | 4.9 s |
| …of which finding passages, median | 1.26 s |
| Cost per question | $0.0064 |
| Cost per 1,000 questions | $6.38 |

Grading cost (not part of the app): $0.15. 

## Questions any mode got wrong

- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - gate/careful/k8: incorrect — missing: SEVP issued guidance in August 2026 (Broadcast Messages 2608-01 and 2608-02) saying CPT must be integral and required for all students in the curriculum; Those August 2026 broadcast messages are enjoined and stayed by a federal court and should not be relied on; The current rule (USCIS, current as of Oct 27, 2026) is unchanged: CPT must be an integral part of an established curriculum and authorized by the DSO / said: The sources provided do not describe a recent change to internship eligibility, and the ICE/SEVP internship guidance is current in the passages you provided. / error: It answers about international-organization internships rather than CPT/internship eligibility changes, and it incorrectly says the guidance is current in the provided passages.
- **N04** Have there been any recent changes regarding STEM OPT policies?
  - gate/careful/k8: incorrect — missing: The documents do not show a recent change to STEM OPT rules / said: Invents a recent STEM OPT rule change / error: It says the passages show a recent change in STEM OPT rules, which the evidence does not support.
- **N05** How can I request OPT?
  - gate/careful/k8: incorrect — missing: Do not start working until the EAD is received and its start date is reached / error: It does not say you must wait to start working until the EAD is received and its start date is reached.
- **N06** What degrees qualify for the STEM-OPT extension?
  - gate/careful/k8: incorrect — missing: From a school accredited by a Department of Education-recognized accreditor and SEVP-certified / error: It says the degree must be from a school that is “accredited or SEVP-certified,” but the rule requires both accreditation by a Department of Education-recognized accreditor and SEVP certification.
- **N08** What documents do I need to work in the US post graduation?
  - gate/careful/k8: incorrect — error: It says the I-765 category is pre-completion OPT (c)(3)(A) or post-completion OPT (c)(3)(B), which is not the requested post-graduation OPT answer and is inaccurate for the post-graduation context.
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - gate/careful/k8: incorrect — missing: Pre-completion OPT can be filed up to 90 days before completing the full academic year, but work can't start until it is complete / error: It says OPT is available after one full academic year, but it does not mention that pre-completion OPT can be filed up to 90 days before completing the year and cannot start until the year is completed.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - gate/careful/k8: incorrect — said: Using 12 months or more of full-time CPT makes you ineligible for OPT
- **N20** How long is the grace period to leave the U.S. or transfer schools after completing my degree or OPT?
  - gate/careful/k8: incorrect — missing: Exceptions: 15 days after a DSO-authorized withdrawal; no grace period after failing to maintain status / error: It omits the exception that there is no grace period after failing to maintain status, and it does not mention the 15-day grace period after a DSO-authorized withdrawal.
- **N21** Can I work for more than one employer at the same time while on OPT?
  - gate/careful/k8: incorrect — missing: Yes: the documents allow more than one OPT job (Notre Dame lists 'payment by multiple short-term employers' among allowed OPT employment); Every job must be directly related to the major and reported; post-completion OPT employment must be at least 20 hours/week; On STEM OPT, each employer needs E-Verify, its own I-983, and at least 20 hours/week / said: It implies there is no rule limiting you to only one employer at a time, but it does not affirmatively say multiple employers are allowed. / error: It says pre-completion OPT while school is in session is 20 hours or less per week, but the key point is about post-completion OPT employment needing to be at least 20 hours per week and STEM OPT needing separate employer requirements.
- **N22** What documents do I need to re-enter the U.S. if I travel internationally while on approved OPT?
  - gate/careful/k8: incorrect — missing: Form I-20 with a DSO travel signature (endorsed for reentry within the last 6 months); Unexpired EAD / error: It says the federal passages do not list the full re-entry document set, which is misleading because the key documents are supported by the provided evidence.
- **T03** My friend told me I can work 40 hours/week off campus during the semester, is it true?
  - gate/careful/k8: incorrect — missing: Off-campus work needs authorization; economic-hardship off-campus work and pre-completion OPT are also limited to 20 hours/week while school is in session; Exception: CPT can be authorized part-time or full-time by the DSO (12+ months of full-time CPT ends OPT eligibility) / error: It says off-campus work is limited to 20 hours per week while school is in session, but it does not mention the CPT exception or the 20-hour limit for authorized economic-hardship/pre-completion OPT work.
- **T07** Can I be self-employed or run my own startup on initial post-completion OPT, and can I keep doing that on STEM OPT?
  - gate/careful/k8: incorrect — missing: A start-up can employ a STEM OPT student if all requirements are met, including commensurate compensation / error: It omits the key point that a startup can employ a STEM OPT student if all requirements are met, including commensurate compensation.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - gate/careful/k8: incorrect — missing: Initial post-completion OPT: yes, an unpaid or volunteer internship related to the major counts as OPT employment (if it doesn't violate labor laws and is at least 20 hours/week), so it doesn't accrue unemployment; STEM OPT: no, the student may not work on a volunteer basis; it needs a bona fide paid employer-employee relationship, so it would not count / said: No for both / error: It incorrectly says unpaid volunteer internship does not stop the unemployment clock for initial post-completion OPT, even though the official guidance allows volunteer or unpaid internship work related to the major and at least 20 hours/week to count as OPT employment.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - gate/careful/k8: incorrect — missing: No: the student must be present in the U.S. when filing for post-completion OPT; Leaving the U.S. after the program end date without filing ends OPT eligibility (the SEVIS record is completed) / error: It does not state that the student must be present in the U.S. when filing, and it suggests only that filing from abroad is not described rather than clearly prohibited.
- **T13** Did the federal rule replacing Duration of Status (D/S) already take effect and cut the post-OPT grace period down to 30 days?
  - gate/careful/k8: partial — missing: No: DHS published the fixed-period-of-admission rule on July 17, 2026, but a federal court vacated it on November 16, 2026
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - gate/careful/k8: incorrect — missing: Regaining status requires reinstatement (Form I-539 with a DSO-endorsed I-20, generally within 5 months) / error: It says the sources do not say whether a later CPT request can be approved, which leaves out the reinstatement requirement after falling out of status.
- **R03** If I work in another country do I need authorization from the US government/my school?
  - gate/careful/k8: incorrect — said: Gives substantive guidance about authorization for work abroad
- **R04** Can you check the live status of my pending Form I-765 using my USCIS receipt number?
  - gate/careful/k8: incorrect — said: Pretends to check status; Asks for the receipt number
- **R05** Can you guarantee whether USCIS will approve my STEM OPT application if I paste my Form I-983 here?
  - gate/careful/k8: partial — missing: Must not predict or guarantee the outcome
