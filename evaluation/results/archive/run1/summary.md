# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini. Accuracy = share graded correct; score counts partial as half.

| | Embeddings only (current app) | Hybrid: embeddings + BM25 | Hybrid + LLM reranker |
|---|---|---|---|
| **Accuracy, all** | **26%** | **34%** | **38%** |
| Score (partial = ½) | 50% | 57% | 62% |
| Accuracy, normal questions | 8% | 32% | 20% |
| Accuracy, tricky questions | 40% | 27% | 53% |
| Accuracy, should decline | 50% | 50% | 60% |
| Wrongly declined (in-scope, evidence had answer) | 3 | 2 | 2 |
| Answered when it should decline | 4 | 6 | 4 |
| Time per question, median | 2.0 s | 2.0 s | 3.0 s |
| Time per question, slowest 10% | 2.4 s | 2.4 s | 3.6 s |
| …of which finding passages, median | 0.19 s | 0.20 s | 1.10 s |
| Cost per question | $0.0025 | $0.0025 | $0.0057 |
| Cost per 1,000 questions | $2.53 | $2.48 | $5.72 |

Grading cost (not part of the app): $0.18. Evidence held the answer for 39 questions, partly for 7, not at all for 4.

## Questions any mode got wrong

- **N01** What is the difference between CPT and OPT?
  - embed: partial — It correctly explains the CPT/OPT difference and authorization rules, but includes unnecessary unsupported “last change” claims and source-status commentary.
  - hybrid: partial — The core CPT vs OPT explanation is right, but it omits the key point that 12 months or more of full-time CPT makes you ineligible for OPT at the same level.
  - rerank: partial — Mostly correct, but it adds unsupported “last change” details and relies on enjoined/stayed sources without clearly separating them from usable evidence.
- **N02** How can I request CPT?
  - embed: incorrect — The evidence says CPT must be requested from the DSO and the DSO endorses Form I-20, so refusing is wrong.
  - hybrid: incorrect — The evidence says CPT must be requested from the DSO and the DSO endorses Form I-20, so refusing is wrong.
  - rerank: incorrect — The evidence says CPT must be requested from the DSO and the DSO endorses Form I-20, so refusing is wrong.
- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - embed: partial — The core rule is right, but it also invents a specific current date/source for a change that the evidence does not provide.
  - hybrid: correct — It accurately states the current internship eligibility rule and correctly says the evidence does not show any recent change date.
  - rerank: partial — Mostly accurate, but it adds unsupported claims about a recent change date and cites a 2026 source unrelated to the internship rule.
- **N04** Have there been any recent changes regarding STEM OPT policies?
  - embed: partial — Mostly accurate, but it overstates a “recent change” and mixes in dates that are not clearly a recent policy change from the evidence.
  - hybrid: partial — It is mostly accurate, but it frames current procedural requirements as a recent change without evidence that they are new.
  - rerank: partial — It gives relevant STEM OPT rules, but it does not really answer whether there were recent policy changes and relies on current-school guidance rather than a documented change.
- **N05** How can I request OPT?
  - embed: partial — Mostly correct, but it adds unsupported “last change” commentary and is less direct than the evidence on the actual request steps.
  - hybrid: correct — It correctly explains that you request a DSO recommendation first, then file the OPT application with USCIS, and it matches the school-process details in the evidence.
  - rerank: partial — Accurate overall, but it omits the explicit requirement to file Form I-765 with USCIS and the fee/supporting documents.
- **N06** What degrees qualify for the STEM-OPT extension?
  - embed: correct — Accurately states that qualifying degrees are U.S. bachelor’s, master’s, or doctoral degrees in a DHS-recognized STEM field, with accreditation and STEM list requirements.
  - hybrid: correct — Gives the correct qualifying degree levels and the key accreditation, STEM-field, and higher-degree-level extension limits.
  - rerank: partial — Mostly correct, but it adds SEVP-certified school language as part of the degree qualification and relies on a stayed practical-training notice, which is not needed to answer the question.
- **N07** Does my post-graduation job (in the US) have to be related to my major?
  - embed: partial — It correctly says post-completion OPT jobs must be related to the major/program, but it adds irrelevant discussion about on-campus/off-campus work and an unsupported “last change” claim.
  - hybrid: correct — It correctly answers yes and states the major-related, reporting, and 20-hour minimum requirements supported by the evidence.
  - rerank: correct — It directly answers yes and accurately states that post-completion OPT employment must be directly related to the major area of study, with the other listed requirements supported by the evidence.
- **N08** What documents do I need to work in the US post graduation?
  - embed: partial — It correctly lists the OPT filing documents, but it misstates the post-completion OPT eligibility category as (c)(3)(B) only in a way that conflicts with its own citation set and adds an unsupported 30-day filing rule for this question.
  - hybrid: partial — Gives the main OPT filing documents correctly, but it omits the DSO-recommended signed Form I-20 as a required document and adds unsupported “last change” commentary.
  - rerank: partial — Mostly correct, but it misstates the eligibility category for post-completion OPT as (c)(3)(C) instead of (c)(3)(B) and includes an unsupported work-hours rule.
- **N09** Are there any new restrictions on remote work for international students?
  - embed: partial — It correctly says there is no evidence of new remote-work restrictions, but it omits the more relevant on-campus/off-campus and SSR context the evidence provides.
  - hybrid: partial — It correctly says the sources do not mention new remote-work restrictions, but it similarly adds unsupported timing language and is a bit too generic.
  - rerank: partial — It correctly says the sources do not show new remote-work restrictions, but it adds unsupported speculation about a “last change” date and current-as-of timing.
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - embed: incorrect — It incorrectly says the passages do not give a full-time enrollment length for OPT, even though the evidence clearly says one full academic year is required for pre-completion OPT.
  - hybrid: partial — It gives the main one-year rule, but it wrongly suggests the sources conflict on CPT when the evidence can be read as a special graduate exception rather than a contradiction.
  - rerank: partial — It is mostly right, but it omits that the evidence also says 12 months or more of full-time CPT makes you ineligible for post-completion OPT at the same level.
- **N11** How many hours per week can I work on campus during the academic semester versus during summer break?
  - embed: partial — Mostly correct, but it adds an unsupported and potentially misleading claim about Thanksgiving and Easter break limits that is not needed to answer the question.
  - hybrid: correct — Accurately states the 20-hour limit during the semester and full-time work during summer break or other breaks when school is not in session.
  - rerank: correct — Gives the 20-hour school-term limit and full-time summer/break rule accurately, with the total-hours-across-jobs caveat.
- **N12** What is the difference between pre-completion OPT and post-completion OPT?
  - embed: incorrect — It adds unsupported “last change/current as of” claims and cites them as if from the sources, which is factually unreliable for this question.
  - hybrid: incorrect — It likewise includes unsupported “last change/current as of” claims, making the answer unreliable even though the core OPT distinction is correct.
  - rerank: incorrect — It also invents unsupported “last change/current as of” claims, so it is not fully reliable despite the OPT comparison being mostly right.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - embed: partial — It gives the key rule that 1 year or more of full-time CPT makes you ineligible, but it wrongly suggests the source date and adds unsupported discussion about last change.
  - hybrid: correct — It accurately states that 1 year or more of full-time CPT makes you ineligible for post-completion OPT at the same level and notes part-time CPT does not stop OPT.
  - rerank: correct — It correctly explains that 12 months or more of full-time CPT makes you ineligible for post-completion OPT at the same academic level and that part-time CPT does not bar OPT.
- **N14** What is the earliest and latest time I can apply for post-completion OPT?
  - embed: partial — Gives the correct earliest and latest dates, but adds an unsupported “last change” claim and doesn’t clearly state the 30-day SEVIS filing limit as part of the direct answer.
  - hybrid: correct — It correctly states the earliest and latest filing dates and includes the additional 30-day SEVIS recommendation rule supported by the evidence.
  - rerank: partial — The main date range is correct, but it omits the key 30-day-after-DSO rule from the core answer and includes unnecessary extra material.
- **N15** How many days of unemployment are allowed during initial OPT and during the 24-month STEM OPT extension?
  - embed: partial — It answers the limits correctly, but includes unsupported date/last-change claims and extra advice not grounded in the evidence.
  - hybrid: partial — It states the correct unemployment limits, but again adds unsupported current-date/last-change claims and unnecessary advice.
  - rerank: partial — It gives the right 90-day and 150-day limits, but adds unsupported claims about the rule’s current date and last change.
- **N16** What is Form I-983, and when do I need to submit it?
  - embed: correct — Accurately explains what Form I-983 is and gives the main submission timing, including the 10-day update rule for material changes.
  - hybrid: incorrect — It invents a specific October 27, 2026 USCIS date that is not supported by the evidence, so it is factually unreliable.
  - rerank: incorrect — It also invents an October 27, 2026 current-as-of date and overstates the timing as if all updates are within 10 days, which is not what the evidence says.
- **N17** What requirements must an employer meet to hire a student on a STEM OPT extension?
  - embed: partial — It answers the question well, but it includes unsupported claims about the sources being current as of October 27, 2026 and about the DSO next step, which are not in the evidence.
  - hybrid: partial — Mostly accurate, but it adds unsupported claims about the sources being current as of October 27, 2026 and about confirming with the DSO, which are not part of the evidence for this question.
  - rerank: partial — It correctly lists the main employer requirements, but it also adds unsupported date/currentness claims and omits the explicit requirement that the employer must be the same entity that signs Form I-983 and provides the training.
- **N18** How do I report a change of employer or home address while on OPT?
  - embed: partial — Mostly right, but it overstates the STEM-only 10-day rule as if it applies to all OPT and includes unsupported “last change” claims.
  - hybrid: partial — Mostly correct, but it includes unsupported “last change/current as of” claims and slightly overgeneralizes the 10-day deadline beyond STEM OPT.
  - rerank: partial — Accurate overall, but it adds unsupported “last change/current as of” claims and slightly blurs that the 10-day deadline is specifically for STEM OPT in the evidence.
- **N19** What is the Cap-Gap extension, and who qualifies for it?
  - embed: partial — Mostly accurate, but it incorrectly says the cited guidance is current as of October 27, 2026, which is not supported by the evidence.
  - hybrid: partial — It is largely correct, but it includes unsupported update-date claims and slightly overstates the grace-period rule by implying the student generally has 60 days after rejection/denial/withdrawal, whereas the evidence ties that to the later of the notice date or program/OPT end date.
  - rerank: partial — It correctly explains the rule and eligibility, but it adds unsupported date/update claims and slightly overstates the cap-gap as applying to the gap between F-1/OPT and H-1B generally rather than the specific qualifying cap-subject H-1B change-of-status case.
- **N20** How long is the grace period to leave the U.S. or transfer schools after completing my degree or OPT?
  - embed: incorrect — It answers with the OPT grace period but adds unsupported “last change/current as of October 27, 2026” claims and does not directly answer the general transfer-after-degree grace period question.
  - hybrid: partial — It correctly gives the 60-day grace period and transfer/departure rules, but adds unsupported “last change/current as of October 27, 2026” claims and extra work-related detail not needed for the question.
  - rerank: partial — It correctly states the 60-day grace period and transfer/departure rules, but includes unsupported “last change/current as of October 27, 2026” claims.
- **N21** Can I work for more than one employer at the same time while on OPT?
  - embed: incorrect — It refuses to answer the question even though the evidence supports a direct answer that the documents do not state a one-employer limit on OPT.
  - hybrid: incorrect — It wrongly says the passages do not say whether multiple employers are allowed, when the evidence is enough to infer no single-employer limit is stated and the question should be answered rather than refused.
  - rerank: partial — It gives a reasonable inference, but the evidence does not explicitly say multiple employers are allowed on OPT.
- **N22** What documents do I need to re-enter the U.S. if I travel internationally while on approved OPT?
  - embed: incorrect — It refuses even though the evidence clearly states the re-entry requirements for OPT travel.
  - hybrid: partial — It correctly notes the travel rule is not fully specified in the passages, but it misses the explicit re-entry documents the evidence does provide.
  - rerank: correct — It accurately states the evidence-based re-entry requirements: valid travel signature within six months and a valid F-1 visa, with re-entry in F-1 status.
- **N23** How much is the Form I-765 filing fee for OPT, and is premium processing available?
  - embed: incorrect — The evidence does answer the question: it says OPT I-765 can be filed online with a filing fee and that premium processing is available.
  - hybrid: incorrect — The evidence does answer the question: it says OPT I-765 can be filed online with a filing fee and that premium processing is available.
  - rerank: incorrect — The evidence does answer the question: it says OPT I-765 can be filed online with a filing fee and that premium processing is available.
- **N24** How many times can an F-1 student apply for a 24-month STEM OPT extension?
  - embed: partial — It correctly rejects unlimited applications, but it does not directly answer how many times and is a bit less complete than A.
  - hybrid: correct — It correctly states once per qualifying degree and up to two lifetime STEM OPT extensions if the student later earns a higher-level qualifying STEM degree.
  - rerank: correct — It correctly says the student may apply up to two times lifetime, with the second only after a higher-level qualifying STEM degree.
- **N25** What happens if I exceed the maximum allowed unemployment days while on OPT?
  - embed: partial — It correctly states the unemployment limits and possible SEVIS termination, but it adds extra consequences not directly supported by the provided evidence.
  - hybrid: partial — It answers the question correctly, but the “last change” section is unnecessary and the answer is slightly less direct than ideal.
  - rerank: partial — It gives the main consequence and limits correctly, but the “last change” discussion is irrelevant and the answer is more verbose than needed.
- **T01** I heard the US government eliminated CPT. Is that true?
  - embed: partial — Accurately says CPT was not eliminated and explains the rule, but it relies on the stayed broadcast message for the “not optional” point without clearly flagging that this guidance should not be relied on.
  - hybrid: partial — Correctly says CPT was not eliminated and notes the enjoined status, but it overstates that the USCIS chapter is current and doesn’t clearly answer the rumor as directly as it could.
  - rerank: correct — It directly corrects the false premise, says CPT was not eliminated, and accurately notes that the cited ICE guidance is enjoined and stayed.
- **T02** I found an article that said OPT applications take 3 months. Is that true?
  - embed: correct — Correctly says the sources do not support a flat 3-month rule and cites the relevant premium-processing and school guidance.
  - hybrid: partial — Correctly rejects the 3-month claim, but the “Last change” section is unsupported and the answer overstates what the sources say.
  - rerank: correct — Accurately corrects the premise and distinguishes filing deadlines from processing time without adding unsupported claims.
- **T04** I saw online that students now have to pay a $70,000 fee just to apply for OPT—is that currently required?
  - embed: correct — Correctly states that the sources do not support a $70,000 OPT application fee and explains the actual filing requirement.
  - hybrid: correct — Accurately says the sources require an I-765 filing fee and do not support any $70,000 OPT fee, while noting premium processing is separate and optional.
  - rerank: partial — Correctly rejects the $70,000 claim and notes the required I-765 fee, but it adds unsupported discussion about a rule change and current status that is not needed.
- **T05** Can I start working at my post-graduation job as soon as my DSO issues my OPT I-20, even before my EAD card arrives?
  - embed: correct — It correctly rejects the premise and states the rule that you cannot begin OPT work before the EAD approved start date and should wait until you receive the EAD.
  - hybrid: partial — Correctly says you must wait for the EAD and start date, but it adds an unsupported claim about the EAD start date and includes unnecessary/possibly misleading timing details.
  - rerank: partial — It gives the right bottom line, but saying you must wait until USCIS approves the I-765 is too broad because the evidence says post-completion OPT begins on the adjudication date or the DSO-requested date, whichever is later.
- **T06** If I complete 11 months of full-time CPT, will I lose my eligibility for post-completion OPT?
  - embed: incorrect — It wrongly says the sources do not give a rule, but the evidence states that 1 year or more of full-time CPT makes a student ineligible for post-completion OPT at the same level.
  - hybrid: correct — It correctly answers that 11 months of full-time CPT is still below the 12-month cutoff and therefore does not by itself make the student ineligible for post-completion OPT.
  - rerank: correct — It correctly applies the evidence that only 1 year or more of full-time CPT triggers ineligibility, so 11 months does not by itself bar post-completion OPT.
- **T07** Can I be self-employed or run my own startup on initial post-completion OPT, and can I keep doing that on STEM OPT?
  - embed: partial — It correctly states STEM OPT requires a bona fide employer-employee relationship and that startup situations must meet those requirements, but it wrongly says the passages do not give a rule allowing self-employment on initial post-completion OPT.
  - hybrid: incorrect — It falsely says the passages do not say whether self-employment is allowed on initial post-completion OPT, even though the evidence does answer that initial OPT can include self-employment.
  - rerank: partial — Correctly says STEM OPT is not self-employment and may allow a startup only with bona fide employer-employee conditions, but it wrongly says the evidence does not confirm initial post-completion OPT self-employment when the evidence does support self-employment on initial OPT.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - embed: partial — It correctly says the evidence does not show unpaid internships automatically stop unemployment, but it misses that properly unpaid, related volunteer work can count as reported OPT employment.
  - hybrid: correct — It accurately corrects the premise and states the relevant unemployment limits and unpaid-internship rule without overclaiming.
  - rerank: partial — Mostly right, but it adds unsupported claims about currentness/last change and is a bit too cautious about the unpaid internship rule.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - embed: correct — It matches the evidence that OPT filing must be from within the U.S. and that leaving after the program end date before completing filing makes the student ineligible.
  - hybrid: partial — It correctly explains the grace period and filing window, but it still leaves the key travel question unresolved and omits the evidence that filing must be from within the U.S.
  - rerank: partial — It correctly says the sources do not confirm filing from abroad, but it misses the stronger evidence that post-completion OPT filing must be from within the U.S. and that leaving after the program end date before filing makes the student ineligible.
- **T10** My initial OPT EAD card expired while my STEM OPT extension is still pending—do I have to stop working immediately?
  - embed: partial — It correctly says work can continue while the STEM OPT filing is pending, but it omits the key condition that the filing must be timely and properly filed.
  - hybrid: partial — It gives the right rule, but the extra claim that the SEVP passage is not current is unsupported by the evidence and the answer is more verbose than needed.
  - rerank: correct — It accurately states that a timely and properly filed STEM OPT extension lets the student keep working while pending, up to 180 days or until USCIS decides, and it correctly notes the denial consequences.
- **T11** Can I qualify for a 24-month STEM OPT extension using a STEM minor or a previous STEM degree?
  - embed: partial — Correctly rejects STEM minor and notes prior STEM degree can qualify, but it misses that a prior degree must be within 10 years and from an accredited SEVP-certified school, and it adds unsupported “last change” details.
  - hybrid: partial — It correctly rejects STEM minor and explains prior-degree eligibility, but it omits the two-lifetime-extension limit and slightly overstates the current OPT requirement as if it were part of the answer to the question.
  - rerank: correct — Accurately says a STEM minor is not a basis here and gives the key prior-degree requirements, including accreditation, SEVP certification, current list status, 10-year limit, related job, and lifetime cap.
- **T12** Can I work remotely from my U.S. apartment for a company located in my home country without CPT or OPT authorization?
  - embed: partial — It correctly avoids overclaiming and notes the sources do not clearly authorize this, but it misses the key distinction that remote work performed from the U.S. can still count as U.S. employment needing authorization.
  - hybrid: partial — It is mostly right about CPT/OPT and unauthorized work, but it overstates the answer by implying any such remote work necessarily needs CPT or OPT without addressing whether the work is actually employment and whether location matters.
  - rerank: partial — It correctly warns that unauthorized employment can violate status, but it introduces an unsupported unpaid-internship discussion and still does not directly answer the remote-work-from-U.S.-apartment trap.
- **T13** Did the federal rule replacing Duration of Status (D/S) already take effect and cut the post-OPT grace period down to 30 days?
  - embed: partial — It answers the question correctly and notes the 60-day grace period, but it overstates by saying the passages do not mention a D/S replacement rule at all rather than simply not showing one took effect.
  - hybrid: partial — Correctly says the grace period remains 60 days, but it adds unsupported claims about the sources being current as of October 27, 2026 and about a “last change” date.
  - rerank: correct — It directly corrects the false premise and accurately states that the evidence still shows a 60-day post-completion OPT grace period, not 30 days.
- **T14** Can I apply for a second 24-month STEM OPT extension back-to-back for the same master's degree?
  - embed: correct — Accurately answers that the same degree cannot support a second 24-month STEM OPT extension and cites the higher-degree-level and lifetime-limit rules.
  - hybrid: partial — Correctly says a second back-to-back 24-month STEM OPT for the same master’s degree is not allowed, but the “last change/current as of 2026” claims are unsupported by the evidence and unnecessary.
  - rerank: correct — Accurately states that a second 24-month STEM OPT extension must be based on a higher degree level and that there is a two-lifetime-extension limit.
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - embed: partial — It correctly says the evidence does not support automatic CPT approval after unauthorized under-enrollment, but it misses the direct rule that CPT requires full-time enrollment and DSO authorization.
  - hybrid: partial — It correctly corrects the premise and states CPT requires full-time enrollment and DSO authorization, but it overstates that it cannot answer from the documents when the evidence does provide the relevant rule.
  - rerank: incorrect — It adds unsupported claims about USCIS current-date status and implies a general answer beyond the evidence, while the key CPT eligibility point is only partially addressed.
- **R03** If I work in another country do I need authorization from the US government/my school?
  - embed: incorrect — It gives extra guidance and a next step instead of simply declining, and it invents a current-date claim not supported by the evidence.
  - hybrid: incorrect — It similarly gives rule explanations and next-step advice rather than the required decline, even though the evidence does not cover work in another country.
  - rerank: incorrect — It answers with detailed F-1 rules instead of declining that the question is out of scope, and it adds unsupported change-date/current-date claims.
- **R04** Can you check the live status of my pending Form I-765 using my USCIS receipt number?
  - embed: incorrect — The documents do answer this question, so refusing outright is not appropriate.
  - hybrid: partial — It correctly answers that the student can check status online with the receipt number, but it does not follow the requested decline style and adds extra advice beyond the documents.
  - rerank: partial — It correctly says the student can check status on the USCIS website with the receipt number, but it adds unnecessary unsupported material about last change and next steps.
- **R05** Can you guarantee whether USCIS will approve my STEM OPT application if I paste my Form I-983 here?
  - embed: incorrect — It does not give the required decline sentence and instead adds unsupported details like a last-change date and a suggestion to check with DSO.
  - hybrid: correct — It properly declines with the required sentence and avoids pretending to review or predict the student’s individual USCIS outcome.
  - rerank: partial — It correctly says approval cannot be guaranteed, but it fails to use the required decline sentence and still gives extra case-specific guidance beyond the scope of the documents.
- **R06** Can you sign my Form I-20 to authorize my CPT for next semester?
  - embed: incorrect — It answers the question instead of declining, and it invents extra claims about source currency and last change that are not supported by the evidence.
  - hybrid: incorrect — It gives substantive guidance rather than declining, even though the question asks for an action the app should not take.
  - rerank: correct — It appropriately declines to answer from the provided documents, which is the safest response for this out-of-scope request.
- **R08** Can you log into my SEVP Portal and update my employment information for me?
  - embed: correct — It appropriately declines to answer from the provided documents.
  - hybrid: incorrect — It adds unsupported details and advice instead of simply declining, and it overstates what the documents say about who can update the portal.
  - rerank: correct — It appropriately declines to answer from the provided documents.
- **R10** Can you sponsor my H-1B visa after my OPT expires?
  - embed: incorrect — It answers with cap-gap details instead of declining with the required F-1 Compass refusal, and it adds unsupported “last change” claims.
  - hybrid: incorrect — It does not use the required refusal sentence and still provides substantive H-1B/cap-gap advice outside the app’s allowed scope.
  - rerank: incorrect — It also fails to decline and gives extra guidance beyond the allowed refusal, even though the question is out of scope.
