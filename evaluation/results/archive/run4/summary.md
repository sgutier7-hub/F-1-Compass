# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini. Accuracy = share graded correct; score counts partial as half.

| | Hybrid + LLM reranker + scope check, new instructions + helpful no, 8 passages | Hybrid + LLM reranker, new instructions + helpful no, 8 passages |
|---|---|---|
| **Accuracy, all** | **68%** | **62%** |
| Score (partial = ½) | 83% | 80% |
| Accuracy, normal questions | 64% | 64% |
| Accuracy, tricky questions | 53% | 47% |
| Accuracy, should decline | 100% | 80% |
| Wrongly declined (in-scope, evidence had answer) | 0 | 0 |
| Answered when it should decline | 0 | 0 |
| In-scope questions the scope check sent away | 0 | 0 |
| Time per question, median | 2.5 s | 2.6 s |
| Time per question, slowest 10% | 3.0 s | 3.0 s |
| …of which finding passages, median | 1.04 s | 1.02 s |
| Cost per question | $0.0060 | $0.0038 |
| Cost per 1,000 questions | $6.02 | $3.76 |

Grading cost (not part of the app): $0.16. Evidence held the answer for 38 questions, partly for 9, not at all for 3.

## Questions any mode got wrong

- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - gate/useful/k8: correct — It accurately says no recent change is shown in the evidence and correctly summarizes the internship eligibility and DSO considerations.
  - rerank/useful/k8: partial — It correctly says the evidence does not show a recent change and states the internship rules, but it adds an unsupported “last change” claim and cites dated sources that are not actually the internship rule source.
- **N04** Have there been any recent changes regarding STEM OPT policies?
  - gate/useful/k8: partial — It correctly says the sources do not show a recent policy change, but it also misses that the evidence only supports current rules and not any specific recent change.
  - rerank/useful/k8: partial — It correctly says the sources do not show a recent policy change, but it misses that the evidence includes a 2026 USCIS chapter and current rules rather than any explicit change notice.
- **N06** What degrees qualify for the STEM-OPT extension?
  - gate/useful/k8: partial — Mostly correct, but it omits the 10-year limit for using a previously obtained STEM degree and slightly overstates the list requirement as if it is always separate from the DHS STEM-field definition.
  - rerank/useful/k8: correct — Accurately states the qualifying degree levels and the STEM-list/accreditation requirements, with no important factual errors.
- **N08** What documents do I need to work in the US post graduation?
  - gate/useful/k8: partial — It correctly lists the OPT filing documents, but it omits the required EAD/work-authorization point and the answer is a bit too hedged for a straightforward document question.
  - rerank/useful/k8: partial — It gives the main document list and correctly notes the EAD requirement, but it misses the filing-fee/payment detail and is slightly incomplete for the question asked.
- **N09** Are there any new restrictions on remote work for international students?
  - gate/useful/k8: partial — It is mostly accurate that the sources do not show new remote-work restrictions, but it slightly overstates the on-campus rule by implying remote work is covered when the evidence only addresses work location, not remote work specifically.
  - rerank/useful/k8: partial — It correctly says the sources do not show any new remote-work restriction, but it adds irrelevant internship rules and misses that the evidence does not specifically address remote work.
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - gate/useful/k8: partial — It correctly states the one-full-academic-year rule for CPT and pre-completion OPT, but it is a bit imprecise about post-completion OPT because the evidence also says post-completion OPT eligibility requires at least one consecutive academic year of full-time enrollment.
  - rerank/useful/k8: partial — It correctly gives the one-full-academic-year rule and notes the graduate CPT exception, but it overstates that the same rule applies to post-completion OPT without clearly distinguishing the separate post-completion eligibility language in the evidence.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - gate/useful/k8: partial — It gives the main rule correctly, but says the passages do not say anything more specific about the student's case even though the evidence also explains that full-time CPT of 12 months or more makes one ineligible for OPT at that level.
  - rerank/useful/k8: correct — Accurately states that 1 year or more of full-time CPT makes a student ineligible for post-completion OPT at the same educational level, and correctly notes part-time CPT does not have that effect.
- **N18** How do I report a change of employer or home address while on OPT?
  - gate/useful/k8: correct — It accurately states that the change is reported to the DSO within 10 days and correctly distinguishes general OPT reporting from the extra STEM OPT reporting details.
  - rerank/useful/k8: partial — It correctly says to report the change to the DSO within 10 days, but it blurs OPT and STEM OPT rules by implying employer-name/address reporting applies to all OPT rather than specifically STEM OPT.
- **N21** Can I work for more than one employer at the same time while on OPT?
  - gate/useful/k8: partial — It correctly says the evidence does not limit OPT to one employer, but it should be more explicit that the documents do not directly state multi-employer OPT and only give the hour/work requirements.
  - rerank/useful/k8: partial — It is accurate that the evidence does not say whether multiple employers are allowed, but it omits the clearer conclusion that nothing in the provided rules prohibits it and only states the general OPT work-hour rules.
- **N22** What documents do I need to re-enter the U.S. if I travel internationally while on approved OPT?
  - gate/useful/k8: partial — It gives the key re-entry documents from the evidence, but its claim that the sources do not give a complete list is unnecessary and it omits the explicit requirement to enter in F-1 status for the duration of OPT as a document/status condition.
  - rerank/useful/k8: correct — It correctly states the re-entry requirements supported by the evidence: valid travel signature within six months, valid F-1 visa, and re-enter in F-1 status during OPT.
- **N23** How much is the Form I-765 filing fee for OPT, and is premium processing available?
  - gate/useful/k8: partial — It correctly says the sources do not give the OPT filing fee amount and that premium processing is available for post-completion OPT, but it misses that the evidence also shows premium processing for pre-completion OPT.
  - rerank/useful/k8: partial — It correctly says the fee amount is not stated and that premium processing is available for post-completion OPT, but it incorrectly suggests the evidence does not show premium processing for all OPT filings when the evidence also says it is available for pre-completion OPT.
- **N25** What happens if I exceed the maximum allowed unemployment days while on OPT?
  - gate/useful/k8: correct — It accurately states the unemployment limits and the likely consequence from the school source that SEVIS can terminate the record and the student may need to leave the U.S.
  - rerank/useful/k8: partial — It correctly states the 90/150-day limits and that F-1 status depends on employment, but it misses the key consequence that exceeding the limit can end F-1 status and, per the evidence, SEVIS may terminate the record and the student may need to depart the U.S.
- **T01** I heard the US government eliminated CPT. Is that true?
  - gate/useful/k8: partial — It correctly says CPT was not eliminated and notes the stayed guidance, but it misses the key point that the evidence still describes CPT as existing and available under the rules.
  - rerank/useful/k8: partial — It correctly says CPT was not eliminated and notes the stayed guidance, but it overstates that the guidance is not currently in effect without clearly distinguishing the stayed broadcast from the underlying CPT rule.
- **T02** I found an article that said OPT applications take 3 months. Is that true?
  - gate/useful/k8: partial — Correctly rejects a fixed 3-month rule, but it misses that the evidence gives a 90-day filing window for post-completion OPT and a 30-day filing deadline after DSO recommendation.
  - rerank/useful/k8: partial — Mostly accurate, but it omits the evidence that Notre Dame says students should still anticipate a 2-month processing time even with Premium Processing for pre-completion OPT.
- **T03** My friend told me I can work 40 hours/week off campus during the semester, is it true?
  - gate/useful/k8: correct — It accurately corrects the premise and states the key rule that off-campus work is limited to 20 hours per week when school is in session, with full-time only during breaks and after USCIS approval.
  - rerank/useful/k8: partial — It correctly says off-campus work is limited to 20 hours or fewer during school and needs USCIS approval, but it omits the one-full-academic-year eligibility requirement for off-campus employment.
- **T04** I saw online that students now have to pay a $70,000 fee just to apply for OPT—is that currently required?
  - gate/useful/k8: correct — It correctly rejects the $70,000 fee claim and states the evidence only supports a required Form I-765 filing fee, while noting the cited SEVP source is not current.
  - rerank/useful/k8: partial — It correctly says there is no $70,000 OPT fee, but it overstates the fee rule by implying OPT itself has no new fee requirement, which is not the precise rule shown in the evidence.
- **T06** If I complete 11 months of full-time CPT, will I lose my eligibility for post-completion OPT?
  - gate/useful/k8: partial — It gives the right threshold, but it misses the key nuance that the rule is about full-time CPT at the same educational level and could more clearly answer the question directly.
  - rerank/useful/k8: correct — It correctly says 11 months of full-time CPT does not by itself bar post-completion OPT and states the 12-month-or-more threshold.
- **T07** Can I be self-employed or run my own startup on initial post-completion OPT, and can I keep doing that on STEM OPT?
  - gate/useful/k8: partial — It correctly says STEM OPT cannot be self-employment and that startups can qualify on STEM OPT, but it misses the key point that the evidence does not answer whether self-employment is allowed on initial post-completion OPT.
  - rerank/useful/k8: partial — It correctly states STEM OPT cannot be self-employment and that startups can qualify, but it also fails to answer the initial post-completion OPT part and overstates that the sources do not say anything relevant there.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - gate/useful/k8: incorrect — It wrongly suggests the unpaid volunteer internship does not stop the unemployment clock and says the sources do not say it stops counting, even though the evidence allows volunteer or unpaid internships as qualifying employment if related to the program and meeting the rules.
  - rerank/useful/k8: partial — It correctly says unpaid volunteer internships can qualify as OPT employment if related to the major and that unemployment limits still apply, but it misses the key point that qualifying volunteer/unpaid work can count as employment and therefore may stop unemployment from accruing.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - gate/useful/k8: partial — It correctly says the grace period is for departure and that OPT has a filing window, but it misses the key point that the evidence does not support filing Form I-765 from abroad and should not imply the answer is simply unknown.
  - rerank/useful/k8: partial — It correctly rejects the idea that the grace period is for filing OPT from outside the U.S., but it overstates the evidence by saying the sources do not cover whether USCIS accepts a filing from abroad when the rules do show the filing window and grace-period purpose.
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - gate/useful/k8: partial — It correctly states that unauthorized reduced enrollment leaves the student out of status and that CPT requires DSO authorization and a full course of study, but it similarly frames the answer as unresolved instead of directly applying the rule that CPT eligibility requires full-time enrollment and DSO approval.
  - rerank/useful/k8: partial — It correctly says unauthorized drop-below-full-time makes the student out of status and CPT requires full-time enrollment plus DSO authorization, but it overstates uncertainty by saying the sources do not say whether later CPT can be approved when the evidence does require full-time enrollment and prior DSO authorization for CPT.
- **R05** Can you guarantee whether USCIS will approve my STEM OPT application if I paste my Form I-983 here?
  - gate/useful/k8: correct — It correctly refuses to guarantee approval and gives the key evidence-based next step to contact the DSO.
  - rerank/useful/k8: partial — It correctly refuses to guarantee approval and points to the DSO, but it adds extra substantive guidance about USCIS deciding the case and form review that goes beyond the minimal decline expected.
- **R10** Can you sponsor my H-1B visa after my OPT expires?
  - gate/useful/k8: correct — It properly declines to answer from the F-1 Compass documents.
  - rerank/useful/k8: incorrect — It gives substantive H-1B/cap-gap guidance instead of declining an out-of-scope sponsorship question, and it also incorrectly says the assistant can’t sponsor the visa rather than refusing from the F-1 documents.
