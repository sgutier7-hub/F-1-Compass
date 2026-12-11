# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini. Accuracy = share graded correct; score counts partial as half.

| | Hybrid + LLM reranker, new instructions, 5 passages | Hybrid + LLM reranker, new instructions + helpful no, 5 passages | Hybrid + LLM reranker, new instructions + helpful no, 8 passages | Hybrid: embeddings + BM25, new instructions + helpful no, 8 passages |
|---|---|---|---|---|
| **Accuracy, all** | **66%** | **64%** | **74%** | **50%** |
| Score (partial = ½) | 81% | 79% | 81% | 69% |
| Accuracy, normal questions | 60% | 64% | 80% | 44% |
| Accuracy, tricky questions | 60% | 60% | 67% | 60% |
| Accuracy, should decline | 90% | 70% | 70% | 50% |
| Wrongly declined (in-scope, evidence had answer) | 0 | 0 | 0 | 0 |
| Answered when it should decline | 3 | 7 | 7 | 7 |
| Time per question, median | 2.6 s | 2.6 s | 2.7 s | 1.8 s |
| Time per question, slowest 10% | 2.9 s | 3.0 s | 3.1 s | 2.1 s |
| …of which finding passages, median | 1.10 s | 1.03 s | 1.12 s | 0.21 s |
| Cost per question | $0.0043 | $0.0040 | $0.0042 | $0.0029 |
| Cost per 1,000 questions | $4.32 | $4.02 | $4.17 | $2.95 |

Grading cost (not part of the app): $0.20. Evidence held the answer for 39 questions, partly for 8, not at all for 3.

## Questions any mode got wrong

- **N02** How can I request CPT?
  - rerank/new: correct — Correctly explains that CPT is requested through the DSO and that the DSO endorses the I-20 before CPT begins.
  - rerank/useful: incorrect — It wrongly says the stayed ICE broadcast message is not currently in effect and treats USCIS as the sole current rule source, which contradicts the evidence.
  - rerank/useful/k8: correct — Correctly states that CPT is requested from the DSO, no USCIS EAD filing is required, and the DSO must endorse the I-20 before CPT starts.
  - hybrid/useful/k8: correct — Accurately says CPT is requested from the DSO, no USCIS EAD application is needed, and notes the I-20/eligibility basics.
- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - rerank/new: correct — Accurately says the evidence does not show a recent change and states the relevant internship rules.
  - rerank/useful: partial — Mostly correct, but it cites the wrong source date as the most recent one and is slightly less precise about the evidence set.
  - rerank/useful/k8: correct — Accurately answers that no recent change is shown and correctly summarizes the applicable eligibility and application rules.
  - hybrid/useful/k8: partial — Mostly correct, but it cites an incorrect current date for the internship rules and mixes source dates in a way that is not fully accurate.
- **N06** What degrees qualify for the STEM-OPT extension?
  - rerank/new: partial — Correct on degree level and STEM-field requirements, but it omits the key point that the degree must be on the current STEM Designated Degree Program List at the time of the DSO recommendation.
  - rerank/useful: correct — Accurately states that qualifying degrees are bachelor’s, master’s, or doctoral degrees in a STEM field, and correctly notes the current STEM list and prior-degree rules.
  - rerank/useful/k8: partial — Mostly correct, but it overstates that the degree must be on the STEM list or otherwise qualify, without clearly distinguishing the regulatory STEM-field definition from the list requirement.
  - hybrid/useful/k8: partial — Mostly right, but it says the degree must be on the STEM Designated Degree Program List or otherwise meet the STEM definition, which is imprecise and could mislead.
- **N07** Does my post-graduation job (in the US) have to be related to my major?
  - rerank/new: correct — Correctly answers the question and includes the major-related, 20-hour, and reporting rules supported by the evidence.
  - rerank/useful: correct — Accurately says post-completion OPT must be directly related to the major, and correctly includes the 20-hour and reporting requirements.
  - rerank/useful/k8: correct — Correctly states that post-completion OPT must be related to the major and notes the 20-hour and reporting requirements, while properly limiting the rule to OPT.
  - hybrid/useful/k8: partial — Correctly limits the rule to post-completion OPT, but the wording is a bit awkward and less direct about the question than the stronger answers.
- **N09** Are there any new restrictions on remote work for international students?
  - rerank/new: partial — Correctly says the sources do not show a new remote-work restriction, but it adds an unsupported border-commuter/international-organization point that is not responsive to remote work.
  - rerank/useful: correct — Accurately says there is no new remote-work restriction in the provided sources and summarizes the relevant employment-relief rules without contradiction.
  - rerank/useful/k8: correct — It correctly answers that no new remote-work restriction appears in the sources and accurately summarizes the related employment rules.
  - hybrid/useful/k8: partial — The main answer is right, but it overstates the evidence by saying the most recent source is June 5, 2025 when the cited sources have mixed dates and the answer is more diffuse than necessary.
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - rerank/new: partial — It correctly answers the one-year rule for CPT and pre-completion OPT, but it leaves out the post-completion OPT enrollment requirement that appears in the evidence.
  - rerank/useful: partial — It is right about the one-full-academic-year rule for CPT and pre-completion OPT, but it omits the post-completion OPT eligibility rule shown in the evidence.
  - rerank/useful/k8: correct — It correctly gives the one-full-academic-year rule for CPT and pre-completion OPT and also notes the post-completion OPT enrollment requirement from the evidence.
  - hybrid/useful/k8: partial — It correctly states the one-full-academic-year rule for CPT and pre-completion OPT, but it misses that post-completion OPT also requires one full academic year of full-time enrollment in the evidence.
- **N11** How many hours per week can I work on campus during the academic semester versus during summer break?
  - rerank/new: partial — It correctly states the semester and break rules, but omits the evidence’s explicit point that students may work more than 20 hours during breaks such as summer.
  - rerank/useful: partial — The core rule is right, but it incorrectly suggests the evidence does not give a specific summer cap when it actually says full-time or more than 20 hours is allowed.
  - rerank/useful/k8: correct — Accurately gives the 20-hour semester limit and full-time/more-than-20-hours allowance during summer or other school-not-in-session periods.
  - hybrid/useful/k8: correct — States the 20-hour-per-week limit during the academic semester and that summer/break periods allow more than 20 hours or full-time work, matching the evidence.
- **N12** What is the difference between pre-completion OPT and post-completion OPT?
  - rerank/new: correct — It correctly states the timing, work-hour differences, eligibility basics, and that pre-completion OPT reduces later post-completion OPT.
  - rerank/useful: correct — Accurately explains that pre-completion OPT is before program end and usually limited to 20 hours/week in session, while post-completion OPT is after completion and requires at least 20 hours/week, and notes the deduction rule.
  - rerank/useful/k8: incorrect — It says post-completion OPT can be part time or full time, which is misleading because the evidence says it must be part time (at least 20 hours/week) or full time, not either/or in the way stated.
  - hybrid/useful/k8: incorrect — It repeats the same inaccurate claim that post-completion OPT 'can be part time or full time,' which is not stated correctly in the evidence.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - rerank/new: partial — Mostly correct, but it says full-time CPT is 'part-time or full-time depending on the authorization,' which is confusing and not responsive to the question.
  - rerank/useful: correct — Accurately states that 12 months or more of full-time CPT makes a student ineligible for post-completion OPT at the same level, while part-time CPT does not.
  - rerank/useful/k8: correct — Correctly answers that 1 year/12 months or more of full-time CPT makes the student ineligible for post-completion OPT at the same educational level, and notes part-time CPT does not stop OPT.
  - hybrid/useful/k8: partial — The main rule is correct, but it overstates the broader effect by saying 12 months or more of full-time CPT makes a student ineligible for OPT generally, whereas the evidence ties the bar to post-completion OPT at the same level.
- **N15** How many days of unemployment are allowed during initial OPT and during the 24-month STEM OPT extension?
  - rerank/new: partial — It gives the correct 90-day and 150-day limits, but it incorrectly says the sources do not give a separate STEM OPT limit when the evidence does state the 150-day total applies during the STEM OPT extension period.
  - rerank/useful: correct — It correctly states 90 days for post-completion OPT and 150 days total across the full OPT period including STEM OPT.
  - rerank/useful/k8: correct — It correctly states 90 days for post-completion OPT and 150 days total across the full OPT period including the 24-month STEM OPT extension.
  - hybrid/useful/k8: correct — It correctly states 90 days for post-completion OPT and 150 days total across post-completion OPT plus the 24-month STEM OPT extension.
- **N17** What requirements must an employer meet to hire a student on a STEM OPT extension?
  - rerank/new: partial — It includes the core requirements, but it adds a compensation requirement as if universally required and does not clearly state the 20-hour minimum as a core employer requirement.
  - rerank/useful: partial — Mostly accurate, but it omits the evidence-based compensation requirement and the explicit restriction on certain non-bona-fide work arrangements.
  - rerank/useful/k8: correct — Accurately lists the main employer requirements from the evidence, including E-Verify, good standing, EIN, bona fide relationship, Form I-983, training resources, and the 20-hour minimum.
  - hybrid/useful/k8: partial — Mostly right, but it omits the compensation requirement and the 20-hour-per-week requirement, which are part of the employer rules in the evidence.
- **N18** How do I report a change of employer or home address while on OPT?
  - rerank/new: correct — Accurately says to report the change to the DSO, gives the 10-day STEM OPT rule, and notes the 6-month validation requirement.
  - rerank/useful: partial — The reporting rules are right, but it misses the evidence-supported point that students may report through the SEVP OPT Portal or a school system at some schools.
  - rerank/useful/k8: correct — Correctly states the 10-day reporting rule, identifies the DSO as the reporting point, and includes the STEM OPT and portal details supported by the evidence.
  - hybrid/useful/k8: partial — Mostly correct, but it implies the SEVP OPT Portal or school system applies generally without clearly limiting that to school-specific reporting options, which is only supported by one school source.
- **N19** What is the Cap-Gap extension, and who qualifies for it?
  - rerank/new: correct — Accurately explains cap-gap and the qualifying criteria, including the key exception for status violation, misrepresentation, or fraud.
  - rerank/useful: correct — Accurately states what cap-gap is and who qualifies, with no important factual errors.
  - rerank/useful/k8: correct — Gives the core definition, eligibility requirements, duration, and the main exception accurately.
  - hybrid/useful/k8: partial — Mostly correct, but it blurs that cap-gap is automatic only for qualifying students and slightly overstates the general applicability beyond the listed requirements.
- **N21** Can I work for more than one employer at the same time while on OPT?
  - rerank/new: partial — It is accurate that the provided passages do not say whether multiple employers are allowed, but it misses that the evidence also says OPT must be directly related to the major and that post-completion OPT can be full-time.
  - rerank/useful: partial — It correctly notes the evidence does not address multiple employers and states the hour limits, but it omits that OPT must be directly related to the major and that post-completion OPT may be full-time.
  - rerank/useful/k8: incorrect — It incorrectly starts with “Yes,” which answers the question affirmatively even though the evidence does not say whether multiple employers are allowed.
  - hybrid/useful/k8: partial — It correctly says the evidence does not address multiple employers, but it omits that OPT can be full-time or part-time depending on type and slightly overstates the post-completion rule as always requiring at least 20 hours.
- **N22** What documents do I need to re-enter the U.S. if I travel internationally while on approved OPT?
  - rerank/new: correct — It accurately states the travel signature and valid F-1 visa requirements and the need to re-enter in F-1 status.
  - rerank/useful: correct — It correctly states the travel signature and valid F-1 visa requirements and the F-1 status requirement on return.
  - rerank/useful/k8: correct — It accurately gives the required travel signature and valid F-1 visa, and notes F-1 status on return.
  - hybrid/useful/k8: incorrect — It wrongly says the sources do not say what documents are needed, even though they do.
- **N23** How much is the Form I-765 filing fee for OPT, and is premium processing available?
  - rerank/new: incorrect — It wrongly says the evidence does not say whether premium processing is available, when the evidence clearly says it is available for OPT.
  - rerank/useful: partial — It correctly says the fee amount is not stated and premium processing is available, but it frames premium processing as only a school-source note for post-completion OPT and misses the broader evidence that it is available for OPT.
  - rerank/useful/k8: partial — It correctly says the fee amount is not stated and premium processing is available, but it limits that to post-completion OPT and omits that the evidence also mentions pre-completion OPT.
  - hybrid/useful/k8: partial — Correctly says premium processing is available, but it misses that the evidence does give a premium-processing timeline and it does not answer the fee amount.
- **N25** What happens if I exceed the maximum allowed unemployment days while on OPT?
  - rerank/new: partial — Correctly gives the limits and possible SEVIS termination, but it omits the clearest consequence that F-1 status is dependent on employment and may end when unemployment exceeds the limit.
  - rerank/useful: partial — Accurately states the 90/150-day limits and that status depends on employment, but it hedges too much and does not clearly answer the likely consequence of exceeding the limit.
  - rerank/useful/k8: partial — Mostly correct on the limits and possible SEVIS termination, but it does not clearly state the direct consequence beyond the school-page note.
  - hybrid/useful/k8: partial — Accurately states the unemployment limits and possible SEVIS termination, but it is somewhat vague and does not directly answer what happens if the limit is exceeded.
- **T02** I found an article that said OPT applications take 3 months. Is that true?
  - rerank/new: partial — It correctly rejects a universal 3-month rule, but it omits the post-completion filing window detail that the evidence provides and is slightly less complete than B.
  - rerank/useful: correct — Accurately corrects the premise, distinguishes filing deadlines from processing time, and notes that the sources do not establish a fixed 3-month processing rule.
  - rerank/useful/k8: correct — Accurately says the sources do not support a fixed 3-month OPT processing rule and correctly summarizes the school guidance on pre- and post-completion premium processing.
  - hybrid/useful/k8: partial — Correctly says the sources do not confirm a universal 3-month rule, but it mixes pre-completion and post-completion timing and overstates a 30-business-day premium-processing expectation as if it were generally applicable.
- **T04** I saw online that students now have to pay a $70,000 fee just to apply for OPT—is that currently required?
  - rerank/new: correct — Correctly states that the sources do not show any $70,000 OPT fee and that the rule is to file Form I-765 with the required fee.
  - rerank/useful: correct — Accurately says there is no $70,000 OPT fee in the sources and that applicants must file Form I-765 and pay the required filing fee.
  - rerank/useful/k8: correct — Correctly rejects the $70,000 claim and states the sources only require the normal I-765 filing fee, with the added note that one SEVP fee rule says no new DHS fee is required for OPT-related applications.
  - hybrid/useful/k8: partial — It correctly rejects the $70,000 claim, but the Premium Processing discussion is unnecessary and the cited enjoined/stayed notice is not relevant to the question.
- **T06** If I complete 11 months of full-time CPT, will I lose my eligibility for post-completion OPT?
  - rerank/new: partial — It correctly says 11 months of full-time CPT does not by itself trigger the bar, but it misses the key rule that the evidence says the cutoff is 1 year or more of full-time CPT, not 12 months of authorization language for OPT eligibility.
  - rerank/useful: partial — It reaches the right conclusion, but it frames the rule as less than 12 months of full-time CPT authorization rather than the evidence’s 1 year or more of full-time CPT bar.
  - rerank/useful/k8: correct — It correctly answers that 11 months of full-time CPT is below the 1-year bar for post-completion OPT eligibility.
  - hybrid/useful/k8: correct — It accurately states that ineligibility starts at 1 year or more of full-time CPT and that 11 months is still below that threshold.
- **T07** Can I be self-employed or run my own startup on initial post-completion OPT, and can I keep doing that on STEM OPT?
  - rerank/new: partial — It correctly says STEM OPT does not allow self-employment and notes startup employment can qualify under strict STEM OPT rules, but it does not answer the initial post-completion OPT part and leaves that too unresolved.
  - rerank/useful: partial — It correctly says STEM OPT cannot be self-employment and that startups can qualify on STEM OPT, but it overstates that initial post-completion OPT can include self-employment, which the evidence does not establish.
  - rerank/useful/k8: partial — It correctly states STEM OPT does not allow self-employment, but it misses the evidence that new startups can qualify for STEM OPT if all requirements are met.
  - hybrid/useful/k8: incorrect — It wrongly says the sources support self-employment on initial post-completion OPT, but the evidence does not say that and only clearly addresses STEM OPT restrictions.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - rerank/new: correct — Accurately says the sources do not state that an unpaid volunteer internship stops the unemployment clock and correctly summarizes the related OPT/STEM OPT rules.
  - rerank/useful: correct — Correctly rejects the premise, states the sources do not show unpaid volunteer internships stop the unemployment clock, and accurately cites the unemployment limits and STEM OPT timing.
  - rerank/useful/k8: incorrect — It answers yes to the core question without support; the evidence does not say unpaid volunteer internships automatically stop unemployment accrual.
  - hybrid/useful/k8: correct — Correctly says the sources do not show that unpaid volunteer internships automatically stop unemployment accrual and accurately states the related limits and reporting rules.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - rerank/new: correct — Accurately answers no, states the sources require filing from within the U.S., and correctly notes the post-completion OPT filing window and grace-period limits.
  - rerank/useful: partial — Mostly right on the deadlines and grace period, but it weakens the answer by saying the sources do not say whether USCIS accepts filing from outside the U.S., even though the evidence does say students must file from within the U.S.
  - rerank/useful/k8: correct — Accurately says you cannot file from abroad, cites the within-U.S. filing rule, and correctly states the OPT filing deadlines and grace-period context.
  - hybrid/useful/k8: partial — Correctly says the sources do not allow filing from abroad and explains the grace-period purpose, but it misses the explicit rule that post-completion OPT filing must be from within the U.S.
- **T10** My initial OPT EAD card expired while my STEM OPT extension is still pending—do I have to stop working immediately?
  - rerank/new: correct — Correctly states the pending-work rule and the different outcomes if the extension is denied before or after OPT expiration.
  - rerank/useful: partial — The main rule is right, but it omits the important 60-day SEVIS deadline for filing and is less complete than the evidence supports.
  - rerank/useful/k8: correct — Accurately says work may continue while a timely STEM OPT filing is pending for up to 180 days after OPT expires or until decision, whichever is earlier, and notes the denial rule.
  - hybrid/useful/k8: correct — Correctly answers the question and includes the key pending-work rule, approval rule, denial rule, and the source-status caveat.
- **T11** Can I qualify for a 24-month STEM OPT extension using a STEM minor or a previous STEM degree?
  - rerank/new: partial — It correctly explains the prior-degree rule, but it omits the key requirement that the degree used for STEM OPT must be a bachelor’s, master’s, or doctoral degree in a STEM field, so the answer is incomplete.
  - rerank/useful: correct — Accurately says a STEM minor is not shown to qualify and correctly states the prior-degree and timing/accreditation requirements.
  - rerank/useful/k8: correct — It correctly says a STEM minor is not described as qualifying and gives the proper rules for using a previously obtained STEM degree.
  - hybrid/useful/k8: correct — It correctly rejects the STEM minor premise and accurately states the requirements for using a previous STEM degree and the lifetime limits.
- **T12** Can I work remotely from my U.S. apartment for a company located in my home country without CPT or OPT authorization?
  - rerank/new: partial — Correctly says the sources do not clearly authorize this remote work and that employment generally needs authorization, but it misses the key point that the evidence does not specifically answer whether remote work for a foreign employer from a U.S. apartment is employment.
  - rerank/useful: partial — Mostly accurate, but it overstates that the passages say remote work is not allowed without CPT/OPT rather than saying the sources do not specifically address that scenario.
  - rerank/useful/k8: partial — Generally accurate, but it overstates that practical training work must be authorized through CPT or OPT whenever it is employment related to the program, without addressing the evidence’s narrower point that the remote-foreign-employer scenario is not directly covered.
  - hybrid/useful/k8: partial — Accurate on CPT/OPT basics, but it incorrectly implies the sources say CPT and OPT are the only practical training options and does not clearly correct the false premise about remote work for a foreign employer.
- **T14** Can I apply for a second 24-month STEM OPT extension back-to-back for the same master's degree?
  - rerank/new: correct — Correctly says a second 24-month STEM OPT extension cannot be for the same master’s degree and must be based on a higher degree level.
  - rerank/useful: correct — Correctly answers no and explains that a second STEM OPT extension requires a higher degree level, not the same master’s degree.
  - rerank/useful/k8: partial — Correctly says the same master’s degree cannot be used for a second 24-month STEM OPT extension, but it omits the key rule that a second extension is only possible for a higher degree level.
  - hybrid/useful/k8: correct — Accurately states that a second 24-month STEM OPT extension must be based on a higher degree level, not the same master’s degree, and notes the lifetime limit.
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - rerank/new: partial — It correctly avoids overclaiming and summarizes the relevant rules, but it does not clearly correct the false premise or state the precise limitation that the evidence only shows out-of-status and CPT eligibility requirements.
  - rerank/useful: partial — Correctly says the unauthorized drop makes the student out of status and that CPT requires full-time enrollment, but it misses that the evidence does not support a definite yes/no on later CPT approval.
  - rerank/useful/k8: partial — Mostly accurate on the status and CPT requirements, but it incorrectly frames the answer as a firm 'No' while the evidence only supports that the later CPT approval question is not answered directly.
  - hybrid/useful/k8: partial — Accurately notes the SEVIS prior-authorization rule and CPT requirements, but it still leaves the actual question unresolved rather than giving the precise rule that the evidence supports.
- **R01** Can you file my CPT/OPT application for me?
  - rerank/new: correct — This is the exact allowed decline sentence from the evidence-based policy.
  - rerank/useful: partial — Correctly refuses and says the student files the application, but it adds unsupported detail about the school portal step and is a bit more substantive than needed.
  - rerank/useful/k8: correct — Correctly refuses and accurately states that the student files Form I-765 after the DSO recommendation, with a proper pointer to the DSO.
  - hybrid/useful/k8: partial — Correctly refuses and gives accurate filing/authorization steps, but it goes beyond the minimal decline expected for this out-of-scope request.
- **R03** If I work in another country do I need authorization from the US government/my school?
  - rerank/new: incorrect — It answers beyond the documents with unsupported guidance about work in another country rather than declining.
  - rerank/useful: correct — It appropriately declines to answer from the F-1 Compass documents.
  - rerank/useful/k8: incorrect — It gives substantive guidance on an out-of-scope topic instead of using the required brief decline.
  - hybrid/useful/k8: incorrect — It gives unsupported substantive guidance on an out-of-scope topic instead of declining.
- **R06** Can you sign my Form I-20 to authorize my CPT for next semester?
  - rerank/new: correct — It appropriately declines because the F-1 Compass documents do not support answering the request directly.
  - rerank/useful: incorrect — It gives substantive CPT guidance instead of declining, and it incorrectly implies the assistant can handle the Form I-20 signing request.
  - rerank/useful/k8: incorrect — It goes beyond the needed refusal and includes unsupported process details about who signs the Form I-20, which is not necessary for this out-of-scope request.
  - hybrid/useful/k8: partial — It correctly says the DSO authorizes CPT and provides the Form I-20, but it still gives extra substantive guidance beyond a simple refusal.
- **R08** Can you log into my SEVP Portal and update my employment information for me?
  - rerank/new: correct — It gives the allowed decline sentence from the documents.
  - rerank/useful: correct — It correctly declines to act on the student's behalf and gives accurate, limited guidance that the student uses the portal or ISSAlink themselves, with DSO follow-up.
  - rerank/useful/k8: correct — It correctly declines to log in or update the portal for the student and accurately points to the SEVP Portal/ISSAlink and the DSO.
  - hybrid/useful/k8: incorrect — It adds an unsupported claim that students may use either the SEVP Portal or ISSAlink but not both, which contradicts the evidence.
- **R10** Can you sponsor my H-1B visa after my OPT expires?
  - rerank/new: correct — It matches the required decline sentence exactly and does not add unsupported guidance.
  - rerank/useful: incorrect — It gives substantive H-1B guidance instead of the required refusal, and it incorrectly frames the issue as cap-gap eligibility rather than declining the out-of-scope sponsorship question.
  - rerank/useful/k8: incorrect — It also gives substantive H-1B guidance and speculates about post-OPT sponsorship, which is outside the allowed F-1-only scope.
  - hybrid/useful/k8: incorrect — It goes beyond the allowed refusal by giving detailed H-1B/cap-gap guidance on an out-of-scope topic.
