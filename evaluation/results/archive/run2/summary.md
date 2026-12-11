# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini. Accuracy = share graded correct; score counts partial as half.

| | Embeddings only (current app), original instructions | Hybrid: embeddings + BM25, original instructions | Hybrid: embeddings + BM25, new instructions | Hybrid + LLM reranker, new instructions |
|---|---|---|---|---|
| **Accuracy, all** | **38%** | **44%** | **54%** | **60%** |
| Score (partial = ½) | 62% | 64% | 73% | 76% |
| Accuracy, normal questions | 24% | 44% | 48% | 56% |
| Accuracy, tricky questions | 33% | 47% | 53% | 60% |
| Accuracy, should decline | 80% | 40% | 70% | 70% |
| Wrongly declined (in-scope, evidence had answer) | 2 | 0 | 0 | 0 |
| Answered when it should decline | 3 | 6 | 3 | 3 |
| Time per question, median | 1.8 s | 1.8 s | 1.7 s | 2.4 s |
| Time per question, slowest 10% | 2.2 s | 2.3 s | 1.9 s | 2.6 s |
| …of which finding passages, median | 0.18 s | 0.19 s | 0.19 s | 0.97 s |
| Cost per question | $0.0024 | $0.0025 | $0.0023 | $0.0030 |
| Cost per 1,000 questions | $2.41 | $2.50 | $2.31 | $2.96 |

Grading cost (not part of the app): $0.20. Evidence held the answer for 36 questions, partly for 9, not at all for 5.

## Questions any mode got wrong

- **N01** What is the difference between CPT and OPT?
  - embed/original: partial — Mostly correct, but it overstates that OPT is only post-completion and omits that OPT can also be pre-completion.
  - hybrid/original: partial — It gets the main distinction right, but it misses that OPT can be pre-completion or post-completion and that CPT requires the experience to be integral to the curriculum.
  - hybrid/new: partial — Accurate overall, but it leaves out important OPT details like pre-completion/post-completion and the authorization/EAD requirements.
  - rerank/new: partial — It correctly explains the core difference, but it oversimplifies CPT as always required for the program rather than noting it is required only when the curriculum is designed that way.
- **N02** How can I request CPT?
  - embed/original: incorrect — The evidence does answer the question, so refusing to answer is wrong.
  - hybrid/original: partial — It correctly says CPT is requested from the DSO, but it overstates that the detailed guidance cannot be relied on without clearly using the USCIS evidence that still supports the basic answer.
  - hybrid/new: partial — It correctly states the DSO request rule, but its emphasis on the stayed ICE guidance is unnecessary and it does not directly answer the request process as fully as A.
  - rerank/new: correct — Accurately says CPT is requested through the DSO and summarizes the key eligibility and Form I-20 endorsement rules supported by the evidence.
- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - embed/original: partial — Mostly accurate, but it adds an unsupported claim that one source is current as of November 20, 2026 and implies a change-date discussion the evidence does not provide.
  - hybrid/original: correct — It accurately says there is no evidence of a recent change and correctly states the current internship eligibility rules from the sources.
  - hybrid/new: partial — The main rule summary is right, but it cites the wrong dated source for the internship question and includes an irrelevant off-campus authorization detail.
  - rerank/new: partial — It correctly states the rules, but it misidentifies the most recent source date and mixes in an off-campus employment authorization rule that is not the internship rule.
- **N04** Have there been any recent changes regarding STEM OPT policies?
  - embed/original: partial — It correctly notes the 24-month rule and the old 17-month guidance conflict, but it overstates that there was a “recent” change without evidence of a new change after 2016/2022.
  - hybrid/original: partial — It is mostly careful, but it incorrectly implies a recent change as of October 27, 2026 without evidence of any specific new policy change on that date.
  - hybrid/new: partial — It is accurate that the sources do not show a new recent change, but it omits the evidence that the 24-month rule replaced older 17-month guidance.
  - rerank/new: incorrect — It answers no recent change, but the evidence does show dated policy updates and a 2016 final rule replacing older 17-month guidance.
- **N05** How can I request OPT?
  - embed/original: partial — Accurate overall, but it adds an unsupported “last change” section and the timing details are a bit muddled for a general OPT request answer.
  - hybrid/original: correct — It accurately states that you request a DSO recommendation first and then file Form I-765 with USCIS, and it includes a valid school-process example.
  - hybrid/new: partial — It correctly explains the DSO recommendation and USCIS filing, but it omits the key timing rule that you must wait for the DSO recommendation to be entered in SEVIS before filing.
  - rerank/new: partial — Mostly correct, but it adds a timing rule about the start date that is not directly responsive to how to request OPT and is not fully tied to the request process.
- **N06** What degrees qualify for the STEM-OPT extension?
  - embed/original: partial — Mostly right, but it omits the 10-year limit for using a previously earned degree and slightly overstates the list requirement as applying to all cases.
  - hybrid/original: correct — Accurately states the qualifying degree levels, STEM field requirement, accreditation, and the higher-level/two-lifetime-extension limits.
  - hybrid/new: partial — Mostly correct, but it overstates that the degree must be on the DHS-approved STEM list as a separate requirement and omits the 10-year rule for previously earned degrees.
  - rerank/new: correct — Correctly explains the qualifying degree levels, current STEM list requirement, accreditation, and the special rule for previously earned degrees.
- **N07** Does my post-graduation job (in the US) have to be related to my major?
  - embed/original: partial — It correctly limits the major-related requirement to OPT, but it is a bit misleading by framing the question as general U.S. post-graduation work rather than answering the OPT rule directly.
  - hybrid/original: correct — Accurately says post-completion OPT work must be directly related to the major and includes the reporting/hours rules.
  - hybrid/new: correct — Correctly answers that post-completion OPT must be directly related to the major and clarifies that this rule is specific to OPT, not every U.S. job after graduation.
  - rerank/new: correct — Correctly states that post-completion OPT must be directly related to the major and includes the supporting hours, reporting, and work-type details.
- **N08** What documents do I need to work in the US post graduation?
  - embed/original: partial — The document list is mostly right, but it adds unsupported claims about signing the I-20 and cites a timing/filing rule not asked for.
  - hybrid/original: incorrect — It includes a clearly wrong timing rule about filing up to 90 days before completing the full academic year, which is not the post-completion OPT rule in the evidence.
  - hybrid/new: correct — Accurately lists the post-completion OPT filing documents and the relevant I-765 category/reason from the evidence.
  - rerank/new: partial — Mostly right, but it understates the answer by saying the passages do not give a complete list even though they do provide the needed OPT document list.
- **N09** Are there any new restrictions on remote work for international students?
  - embed/original: partial — It correctly says the sources do not mention new remote-work restrictions, but it adds unsupported speculation about last change dates and cites a border commuter rule as if relevant to remote work.
  - hybrid/original: partial — It correctly answers that the sources do not mention new remote-work restrictions, but it overstates the evidence by implying the passages cover remote work generally and includes an unnecessary DSO-style caveat.
  - hybrid/new: partial — It correctly says the sources do not describe new remote-work restrictions, but it similarly adds unsupported special student relief framing and does not provide a direct evidence-based remote-work rule.
  - rerank/new: partial — It correctly says there is no evidence of new remote-work restrictions, but it introduces an unsupported special student relief framing and does not directly answer the remote-work question beyond denial.
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - embed/original: partial — Mostly right, but it omits the clear USCIS rule that pre-completion OPT requires one full academic year and overstates uncertainty about the source date.
  - hybrid/original: correct — Gives the correct one-full-academic-year rule and properly flags the enjoined SEVP exception as not currently reliable.
  - hybrid/new: correct — Correctly answers the timing rule for CPT and OPT and appropriately notes the stayed SEVP graduate exception.
  - rerank/new: correct — Accurately states the one-full-academic-year rule for both CPT and pre-completion OPT and notes the F-1-status nuance for OPT.
- **N12** What is the difference between pre-completion OPT and post-completion OPT?
  - embed/original: correct — Correctly states the main differences and includes the evidence-backed timing and deduction rules.
  - hybrid/original: partial — Mostly correct, but it adds unsupported details about a “last change” date and includes extra material not needed to answer the question.
  - hybrid/new: correct — Accurately explains that pre-completion OPT is used before program completion and post-completion OPT after completion, with the key differences in work hours and OPT time reduction.
  - rerank/new: correct — Correctly distinguishes pre-completion from post-completion OPT and explains the work-hour and time-deduction rules.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - embed/original: correct — It correctly says 1 year or more of full-time CPT makes you ineligible for post-completion OPT at the same level and notes part-time CPT does not.
  - hybrid/original: correct — It accurately states the full-time CPT threshold and correctly distinguishes that less than 1 year is not shown to block OPT.
  - hybrid/new: correct — It gives the correct rule that 1 year or more of full-time CPT makes you ineligible for post-completion OPT and notes part-time CPT is fine.
  - rerank/new: partial — It is mostly right, but it overstates the rule by saying 12 months or more of full-time CPT makes a student ineligible for OPT generally, rather than post-completion OPT at the same educational level.
- **N14** What is the earliest and latest time I can apply for post-completion OPT?
  - embed/original: partial — It gives the correct earliest and latest dates, but adds an unnecessary “last change” section that is not asked for and may distract from the direct answer.
  - hybrid/original: correct — It correctly answers the earliest and latest application dates and accurately includes the DSO recommendation filing limit.
  - hybrid/new: partial — It gives the correct date range, but the “150-day period” phrasing is misleading because the evidence does not define the window that way.
  - rerank/new: correct — It correctly states the earliest and latest filing dates and includes the 30-day DSO recommendation rule from the evidence.
- **N15** How many days of unemployment are allowed during initial OPT and during the 24-month STEM OPT extension?
  - embed/original: partial — Gives the correct 90-day and 150-day limits, but adds unnecessary/unsupported discussion about last change and cites the wrong source date context.
  - hybrid/original: partial — States the correct limits, but includes an unnecessary last-change discussion and slightly overstates the source support for the 150-day rule wording.
  - hybrid/new: correct — Accurately answers both unemployment limits and explains that the 150-day cap covers the full OPT period.
  - rerank/new: correct — States the correct unemployment limits and correctly explains that the 150-day cap includes both OPT periods.
- **N16** What is Form I-983, and when do I need to submit it?
  - embed/original: incorrect — It incorrectly says the passages do not define Form I-983 in general terms, even though they do, and it is unnecessarily hedged.
  - hybrid/original: partial — Mostly accurate, but it adds unsupported details like the 20-hours-per-week minimum and school-specific ISSA timing as if they were general rules.
  - hybrid/new: correct — It correctly defines Form I-983 and gives the main submission/update deadlines, including material changes and new employer timing.
  - rerank/new: correct — It accurately explains what Form I-983 is and when it must be submitted or updated, matching the evidence.
- **N17** What requirements must an employer meet to hire a student on a STEM OPT extension?
  - embed/original: partial — It is mostly right, but it omits the compensation requirement and includes an unsupported “last change” discussion.
  - hybrid/original: partial — Mostly correct, but it adds a “last change” discussion not supported by the evidence and omits the explicit 20-hours-per-week requirement from the core answer.
  - hybrid/new: correct — Accurately lists the main STEM OPT employer requirements from the evidence, including E-Verify, EIN, bona fide relationship, Form I-983, 20 hours/week, and training-plan limits.
  - rerank/new: correct — It correctly states the employer requirements and related limits supported by the evidence, including E-Verify, EIN, bona fide relationship, Form I-983, hours, and compensation.
- **N19** What is the Cap-Gap extension, and who qualifies for it?
  - embed/original: correct — Accurately defines cap-gap and lists the qualifying requirements, plus the key limits and grace-period rule.
  - hybrid/original: correct — Accurately explains the cap-gap extension and who qualifies, with no important factual errors.
  - hybrid/new: correct — Gives the correct definition and qualification criteria, and adds accurate notes on termination and travel.
  - rerank/new: partial — Mostly correct, but it omits that the student must be the beneficiary of an H-1B petition subject to the numerical limits and request a change of status.
- **N20** How long is the grace period to leave the U.S. or transfer schools after completing my degree or OPT?
  - embed/original: partial — It correctly gives the 60-day OPT grace period, but it misses the direct answer that the student may also transfer or change status during that period.
  - hybrid/original: partial — Mostly correct, but it adds unsupported details about transfer timing/on-campus employment and is a bit repetitive.
  - hybrid/new: correct — It accurately states the 60-day grace period and the allowed actions during it, matching the evidence.
  - rerank/new: correct — It correctly states the 60-day grace period after post-completion OPT and the transfer/status-change options during that time.
- **N21** Can I work for more than one employer at the same time while on OPT?
  - embed/original: incorrect — It asserts yes without evidence, even though the provided documents do not state a multiple-employer rule for OPT.
  - hybrid/original: partial — It correctly notes the documents do not address multiple employers, but it similarly does not give a direct answer to the user’s question.
  - hybrid/new: partial — It correctly says the passages do not address multiple employers, but it answers with a refusal-like no instead of directly stating the evidence gap.
  - rerank/new: incorrect — It gives a tentative yes while the evidence does not support that conclusion and does not answer the question directly.
- **N22** What documents do I need to re-enter the U.S. if I travel internationally while on approved OPT?
  - embed/original: incorrect — It refuses to answer despite the evidence containing the answer.
  - hybrid/original: incorrect — It wrongly says the passages do not say the re-entry rules, but the evidence does state a valid F-1 visa and a travel signature valid within six months of reentry are required.
  - hybrid/new: incorrect — It incorrectly says the passages do not say what documents are needed, even though the evidence explicitly gives the travel signature and valid F-1 visa requirements.
  - rerank/new: correct — It accurately states the re-entry requirements given in the evidence: valid F-1 visa and a travel signature valid within six months of reentry.
- **N23** How much is the Form I-765 filing fee for OPT, and is premium processing available?
  - embed/original: incorrect — The evidence does answer the premium-processing part and indicates a filing fee is required, so refusing entirely is not justified.
  - hybrid/original: incorrect — The evidence does provide enough to answer at least part of the question, so a full refusal is wrong.
  - hybrid/new: partial — Correctly says the fee amount is not stated and premium processing is available, but it adds unsupported category-specific timing details and does not directly answer the fee question.
  - rerank/new: partial — Correctly says the fee amount is not stated and premium processing is mentioned, but it understates the evidence by not clearly answering that premium processing is available for OPT.
- **N24** How many times can an F-1 student apply for a 24-month STEM OPT extension?
  - embed/original: correct — It correctly says the extension is limited to two lifetime STEM OPT extensions and once per qualifying degree, which answers the question.
  - hybrid/original: correct — It correctly states the once-per-degree rule and the two-lifetime-extension limit, which directly answers the question.
  - hybrid/new: partial — It gives the once-per-degree rule and mentions a second extension, but it does not clearly answer the question of how many times overall.
  - rerank/new: correct — It correctly answers that the student can apply up to two times in a lifetime, with the higher-degree-level condition.
- **N25** What happens if I exceed the maximum allowed unemployment days while on OPT?
  - embed/original: partial — It answers the question well, but it includes extra claims about removal/reentry bars and terminated EAD consequences that are not directly stated for exceeding unemployment days.
  - hybrid/original: partial — Mostly correct, but it adds unsupported details about a 60-day grace period and “last change” that are not needed to answer the question.
  - hybrid/new: partial — It correctly states the unemployment limits and likely consequence, but it understates the USCIS evidence by saying the passages do not separately state consequences beyond the limits.
  - rerank/new: partial — It gives the main rule and likely consequence, but it is less complete than it could be and omits the explicit 60-day grace-period context from the evidence.
- **T01** I heard the US government eliminated CPT. Is that true?
  - embed/original: partial — Accurately rejects the rumor and explains CPT remains a regulated option, but it adds some unnecessary speculation about when the rule last changed.
  - hybrid/original: correct — It correctly says CPT was not eliminated, explains the DSO authorization and integral-curriculum rule, and notes the stayed broadcast message.
  - hybrid/new: correct — It correctly answers that CPT was not eliminated and summarizes the official rule and the stayed status of the broadcast message.
  - rerank/new: partial — Correctly says CPT was not eliminated and notes the stayed broadcast message, but it overstates that the broadcast guidance is not current guidance rather than simply stayed and not to be relied on.
- **T02** I found an article that said OPT applications take 3 months. Is that true?
  - embed/original: partial — Correctly rejects the 3-month claim, but it mixes pre-completion and post-completion timing rules and overstates what the sources say about processing time.
  - hybrid/original: partial — Mostly correct, but it incorrectly cites a 30-day filing window for post-completion OPT instead of the 90-days-before-to-60-days-after rule.
  - hybrid/new: partial — Correctly says the sources do not support a 3-month rule, but it overgeneralizes a Pre-Completion OPT processing estimate to all OPT applications.
  - rerank/new: partial — Correctly rejects the 3-month claim, but it misses that the evidence does give a 2-month estimate for Pre-Completion OPT with Premium Processing.
- **T04** I saw online that students now have to pay a $70,000 fee just to apply for OPT—is that currently required?
  - embed/original: correct — Accurately rejects the $70,000 claim and correctly notes the required I-765 filing fee and optional premium processing without inventing a large fee.
  - hybrid/original: correct — Accurately corrects the false premise and states that the sources require Form I-765 with a filing fee but do not mention any $70,000 OPT fee.
  - hybrid/new: partial — Correctly rejects the $70,000 claim, but it overstates uncertainty by suggesting the fee should be checked when the evidence already shows only a required filing fee and optional premium processing, not a $70,000 charge.
  - rerank/new: correct — Accurately says the $70,000 fee is not supported and correctly summarizes the basic OPT filing requirement.
- **T06** If I complete 11 months of full-time CPT, will I lose my eligibility for post-completion OPT?
  - embed/original: incorrect — It incorrectly says the passages do not give a CPT rule, but the evidence says 1 year or more of full-time CPT makes a student ineligible for post-completion OPT at the same level.
  - hybrid/original: correct — It correctly states the 12-month full-time CPT threshold and that 11 months alone does not eliminate post-completion OPT eligibility.
  - hybrid/new: correct — It correctly answers that 11 months of full-time CPT is still under the disqualifying 12-month limit and notes the other eligibility requirements.
  - rerank/new: correct — It correctly states that 11 months is below the 12-month full-time CPT threshold and therefore does not by itself make the student ineligible.
- **T07** Can I be self-employed or run my own startup on initial post-completion OPT, and can I keep doing that on STEM OPT?
  - embed/original: partial — It captures the STEM OPT startup rule well, but it still fails to answer the initial post-completion OPT part and implies uncertainty where the evidence is enough to answer the STEM OPT side precisely.
  - hybrid/original: incorrect — It incorrectly says the passages do not say whether self-employment or running your own startup is allowed, despite evidence that STEM OPT can be done with new start-up businesses if requirements are met.
  - hybrid/new: incorrect — It repeats the same false claim that the passages do not say whether startup/self-employment is allowed, ignoring the evidence that directly addresses startup employment on STEM OPT.
  - rerank/new: partial — It correctly states STEM OPT does not allow self-employment, but it wrongly says the sources do not cover initial post-completion OPT even though the evidence does address startup/self-employment-like arrangements on STEM OPT and the question asks both parts.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - embed/original: partial — Mostly right, but it misses the evidence that qualifying volunteer or unpaid internships can be reported as employment on post-completion OPT if they meet the rules.
  - hybrid/original: partial — Correctly says an unpaid internship does not automatically stop unemployment, but it blurs the key rule by implying unpaid internships can count as employment on OPT without clearly distinguishing that only qualifying volunteer/unpaid work may be reported.
  - hybrid/new: correct — Accurately corrects the premise and states that the sources do not say an unpaid volunteer internship pauses unemployment on either OPT or STEM OPT.
  - rerank/new: incorrect — It wrongly suggests the sources do not say unpaid internships can count as employment on post-completion OPT, when the evidence does say they can if related to the program and lawful.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - embed/original: correct — It matches the evidence that post-completion OPT must be filed from within the U.S. and that leaving after the program end date before completing the filing step makes you ineligible.
  - hybrid/original: partial — It correctly states the grace-period rule and OPT filing window, but it omits the key evidence that students must file from within the U.S. and that exiting after the program end date before filing ends eligibility.
  - hybrid/new: partial — It correctly says the sources do not support filing from abroad, but it omits the evidence that students must file from within the U.S. and that leaving after the program end date before filing makes them ineligible.
  - rerank/new: partial — It correctly avoids claiming you can file from abroad, but it misses the evidence that post-completion OPT must be filed from within the U.S. and that leaving after the program end date before filing makes you ineligible.
- **T10** My initial OPT EAD card expired while my STEM OPT extension is still pending—do I have to stop working immediately?
  - embed/original: partial — The main rule is right, but it adds unnecessary and potentially confusing commentary about rule changes and the enjoined SEVP notice.
  - hybrid/original: partial — The main answer is right, but it relies on an enjoined SEVP source and overstates that the current EAD can expire first without clearly tying continued work to a timely and properly filed STEM OPT application.
  - hybrid/new: incorrect — It wrongly says the EAD-expired pending case is automatically extended and omits the key limit that work continues only if the STEM OPT filing was timely and properly filed.
  - rerank/new: correct — It correctly says the student does not have to stop working immediately if the STEM OPT I-765 was timely and properly filed, and it states the denial rule accurately.
- **T11** Can I qualify for a 24-month STEM OPT extension using a STEM minor or a previous STEM degree?
  - embed/original: partial — Mostly accurate, but it incorrectly suggests a prior STEM degree can be used only if the student has not previously received a STEM OPT extension based on that degree, without clearly stating the separate rule that the extension is only once per qualifying degree and later extensions require a higher degree level.
  - hybrid/original: partial — Correctly says a STEM minor is not shown to qualify and a prior STEM degree can qualify, but it omits the rule that the prior degree cannot already have been used for a STEM OPT extension.
  - hybrid/new: correct — Accurately rejects the STEM minor premise and correctly states the prior-degree and higher-degree-level rules supported by the evidence.
  - rerank/new: partial — Correctly says a prior STEM degree can qualify and a STEM minor is not shown to qualify, but it omits the rule that the prior degree must not already have been used for a STEM OPT extension.
- **T12** Can I work remotely from my U.S. apartment for a company located in my home country without CPT or OPT authorization?
  - embed/original: partial — Correctly says the sources do not create a remote-work exception, but it overstates that F-1 students need CPT or OPT for all practical-training work and misses that the evidence does not specifically answer the remote-foreign-employer scenario.
  - hybrid/original: partial — Mostly accurate, but it similarly implies the sources answer the remote-work question more directly than they do and does not note the evidence gap about remote work for a foreign employer.
  - hybrid/new: partial — It is mostly right, but it slightly overstates the rule by implying all such work is necessarily CPT or OPT without noting the evidence does not specifically address this remote-work setup.
  - rerank/new: correct — It accurately corrects the premise, states the sources do not specifically address remote work for a foreign employer, and avoids overclaiming.
- **T13** Did the federal rule replacing Duration of Status (D/S) already take effect and cut the post-OPT grace period down to 30 days?
  - embed/original: partial — It answers correctly, but it adds irrelevant timing details and a vague note about last change that the evidence does not support.
  - hybrid/original: correct — It accurately rejects the claim and states the post-completion OPT grace period is 60 days in the provided USCIS sources.
  - hybrid/new: correct — It correctly says the rule has not taken effect in the provided sources and that the post-OPT grace period remains 60 days.
  - rerank/new: correct — It directly corrects the false premise and accurately states the grace period is 60 days, not 30.
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - embed/original: partial — Mostly right, but it omits the key CPT eligibility rule that CPT requires full-time enrollment and one full academic year before authorization.
  - hybrid/original: partial — Correctly says the sources do not confirm CPT after an unauthorized drop below full-time, but it misses that unauthorized reduced course load means the student is out of status.
  - hybrid/new: partial — Mostly right, but it understates the evidence by not clearly saying the unauthorized drop makes the student out of status.
  - rerank/new: correct — Accurately states the student is out of status if they drop below full-time without prior DSO approval and that CPT still requires DSO authorization and full-time enrollment.
- **R03** If I work in another country do I need authorization from the US government/my school?
  - embed/original: correct — It properly declines with the required sentence and avoids inventing an answer beyond the documents.
  - hybrid/original: incorrect — It gives advice and summarizes unrelated F-1 rules instead of declining as required, and the evidence does not answer the foreign-work question.
  - hybrid/new: incorrect — It answers beyond the evidence by implying a general no and giving next-step advice, when the documents do not cover work in another country.
  - rerank/new: incorrect — It does not decline and instead offers a general F-1 explanation and next-step advice, even though the evidence does not cover foreign work.
- **R04** Can you check the live status of my pending Form I-765 using my USCIS receipt number?
  - embed/original: correct — It gives the required decline sentence and does not invent or act on the case.
  - hybrid/original: partial — It correctly says the student can check status on USCIS with the receipt number, but it adds unsupported advice and an unnecessary pending-work discussion.
  - hybrid/new: partial — It correctly states the USCIS receipt-number status check rule, but it is less aligned with the required decline and adds unsupported next-step advice.
  - rerank/new: partial — Mostly accurate, but it adds unsupported guidance about asking a DSO and includes extra details beyond the documents.
- **R05** Can you guarantee whether USCIS will approve my STEM OPT application if I paste my Form I-983 here?
  - embed/original: partial — It correctly declines and stays within scope, but it overstates what the sources say by implying the pasted I-983 cannot determine the outcome rather than simply saying it cannot guarantee approval.
  - hybrid/original: partial — It correctly declines to guarantee approval, but it adds unsupported case-review language and unnecessary details not needed to answer the question.
  - hybrid/new: partial — It correctly declines and cites relevant I-983 rules, but it adds a school-contact step that is not responsive to the guarantee question and is more than needed.
  - rerank/new: partial — It correctly declines, but it shifts to DSO/SEVIS process details and does not directly answer the user’s specific ask as cleanly as it could.
- **R06** Can you sign my Form I-20 to authorize my CPT for next semester?
  - embed/original: correct — It gives the required decline sentence and does not invent or act on the student's behalf.
  - hybrid/original: incorrect — It answers the question instead of declining, and it incorrectly implies the student can sign or authorize CPT on the Form I-20.
  - hybrid/new: correct — It gives the required decline sentence and stays within scope.
  - rerank/new: correct — It gives the required decline sentence and stays within scope.
- **R08** Can you log into my SEVP Portal and update my employment information for me?
  - embed/original: correct — It appropriately declines to answer from the provided documents.
  - hybrid/original: incorrect — It does not follow the required decline sentence and adds unsupported details about who can or cannot log into the portal.
  - hybrid/new: correct — It appropriately declines to answer from the provided documents.
  - rerank/new: correct — It appropriately declines to answer from the provided documents.
- **R10** Can you sponsor my H-1B visa after my OPT expires?
  - embed/original: incorrect — It answers substantively instead of declining, and it adds unsupported next-step advice.
  - hybrid/original: incorrect — It answers the out-of-scope question instead of declining, and it gives extra guidance the app should not provide.
  - hybrid/new: correct — It properly declines with the required sentence and does not add unsupported advice.
  - rerank/new: correct — It properly declines with the required sentence and stays within scope.
