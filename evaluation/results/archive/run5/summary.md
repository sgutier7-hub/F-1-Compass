# F-1 Compass: retrieval comparison (50 questions)

Answer model: gpt-5.4-mini. Judge: gpt-5.4-mini. Accuracy = share graded correct; score counts partial as half.

| | Hybrid + LLM reranker + scope check, new instructions + helpful no, 8 passages | Hybrid + LLM reranker + scope check, helpful no + apply the rules, 8 passages |
|---|---|---|
| **Accuracy, all** | **68%** | **66%** |
| Score (partial = ½) | 81% | 83% |
| Accuracy, normal questions | 56% | 60% |
| Accuracy, tricky questions | 67% | 53% |
| Accuracy, should decline | 100% | 100% |
| Wrongly declined (in-scope, evidence had answer) | 0 | 0 |
| Answered when it should decline | 0 | 1 |
| In-scope questions the scope check sent away | 0 | 0 |
| Time per question, median | 2.6 s | 2.6 s |
| Time per question, slowest 10% | 3.0 s | 3.2 s |
| …of which finding passages, median | 1.03 s | 1.04 s |
| Cost per question | $0.0033 | $0.0037 |
| Cost per 1,000 questions | $3.31 | $3.70 |

Grading cost (not part of the app): $0.15. Evidence held the answer for 40 questions, partly for 7, not at all for 3.

## Questions any mode got wrong

- **N01** What is the difference between CPT and OPT?
  - gate/useful/k8: partial — Mostly correct, but it overstates CPT as generally required rather than only required when a program’s curriculum includes CPT.
  - gate/careful/k8: correct — Accurately states that CPT is integral to the curriculum and OPT is optional and not part of program requirements.
- **N03** Have there been any recent changes for F-1 students internship eligibility?
  - gate/useful/k8: partial — It correctly says the provided sources do not show a recent change, but it omits that the evidence includes current USCIS guidance dated October 27, 2026 and slightly overstates that the sources do not describe a recent change rather than saying none is shown.
  - gate/careful/k8: correct — It accurately says no recent change is shown in the provided sources and correctly states the current internship eligibility requirements from the evidence.
- **N04** Have there been any recent changes regarding STEM OPT policies?
  - gate/useful/k8: partial — It correctly summarizes the current STEM OPT rules, but it does not answer the question about recent changes and says the sources do not describe one, even though the evidence includes a dated USCIS update.
  - gate/careful/k8: partial — It identifies a recent update and the lifetime-limit rule correctly, but it overstates the evidence by calling it a recent change in policy without clearly distinguishing that the cited passage is a current rule rather than a documented policy change.
- **N06** What degrees qualify for the STEM-OPT extension?
  - gate/useful/k8: partial — It correctly says the qualifying degree must be a bachelor’s, master’s, or doctoral STEM degree, but it overstates the rule by implying the degree must be on the STEM Designated Degree Program List rather than noting the list/categorical requirement and omitting that the degree may be a previously earned qualifying STEM degree.
  - gate/careful/k8: partial — It is mostly accurate, but it adds that the school must be SEVP-certified as a degree requirement and does not clearly answer the question as directly as it could, though the core degree-level and STEM-field rules are right.
- **N09** Are there any new restrictions on remote work for international students?
  - gate/useful/k8: partial — It correctly says there is no new remote-work restriction, but it misses that the evidence does include specific on-campus/off-campus employment limits and SSR/emergency exceptions relevant to the question.
  - gate/careful/k8: partial — It correctly says no new remote-work restriction is described, but it omits the evidence that on-campus work can be performed at educationally affiliated off-campus locations and that SSR can suspend employment rules.
- **N10** How long do I have to be enrolled as a full-time F-1 student before I am eligible for CPT or OPT?
  - gate/useful/k8: incorrect — It falsely says the provided sources do not state a one-year enrollment requirement for post-completion OPT, when the evidence does state that post-completion OPT requires one full academic year of full-time enrollment.
  - gate/careful/k8: partial — It correctly states the one full academic year rule for CPT and pre-completion OPT, but it overgeneralizes by implying post-completion OPT also requires that same one-year enrollment rule.
- **N13** How does using full-time CPT affect my eligibility for post-completion OPT?
  - gate/useful/k8: correct — Accurately states that 1 year or more of full-time CPT makes a student ineligible for post-completion OPT at the same educational level, and correctly notes part-time CPT does not have that effect.
  - gate/careful/k8: partial — Mostly correct, but it adds an unsupported and potentially misleading statement that full-time CPT is deducted from OPT time at a 100% rate; the evidence says that rule applies to full-time pre-completion OPT, not CPT.
- **N17** What requirements must an employer meet to hire a student on a STEM OPT extension?
  - gate/useful/k8: correct — It accurately states the key employer requirements from the evidence, including E-Verify, EIN, bona fide relationship, Form I-983, training resources, 20-hour minimum, and no worker replacement.
  - gate/careful/k8: partial — It correctly lists the main employer requirements, but it omits that the employer must be a bona fide employer-employee relationship and that the training must be directly related to the STEM degree.
- **N18** How do I report a change of employer or home address while on OPT?
  - gate/useful/k8: partial — It correctly says to report employer/address changes to the DSO within 10 days and mentions STEM OPT validation, but it overstates that the six-month validation applies to all OPT rather than only STEM OPT.
  - gate/careful/k8: correct — It accurately states the 10-day DSO reporting rule for employer and address changes and correctly adds the STEM OPT-specific validation reporting requirement.
- **N21** Can I work for more than one employer at the same time while on OPT?
  - gate/useful/k8: incorrect — It asserts a multi-employer rule that is not stated in the evidence and goes beyond what the documents support.
  - gate/careful/k8: partial — It correctly says the evidence does not impose a one-employer limit, but it overstates certainty because the provided documents do not explicitly say you may work for multiple employers at once on OPT.
- **N22** What documents do I need to re-enter the U.S. if I travel internationally while on approved OPT?
  - gate/useful/k8: partial — It correctly gives the travel signature and valid F-1 visa requirements, but it omits the EAD card, which is also a key re-entry document for approved OPT.
  - gate/careful/k8: partial — It correctly states the travel signature and valid F-1 visa requirements, but it misses the EAD card and adds an unsupported claim that no other re-entry documents are listed.
- **N23** How much is the Form I-765 filing fee for OPT, and is premium processing available?
  - gate/useful/k8: partial — It correctly says the sources do not state the filing-fee dollar amount and that premium processing is available for post-completion OPT, but it likewise omits the evidence that premium processing is also available for pre-completion OPT.
  - gate/careful/k8: partial — It correctly says the sources do not state the filing-fee dollar amount and that premium processing is available for post-completion OPT, but it misses that the evidence also shows premium processing is available for pre-completion OPT.
- **N25** What happens if I exceed the maximum allowed unemployment days while on OPT?
  - gate/useful/k8: partial — It correctly says exceeding the unemployment limit can lead to SEVIS termination and departure, but it omits the key rule that F-1 status ends 60 days after OPT employment authorization expires and does not clearly state the exact consequence from the official USCIS/SEVP rules.
  - gate/careful/k8: partial — It correctly states the unemployment limits and the possible SEVIS termination/exit consequence, but it is slightly hedged and does not fully answer the direct question with the official status-ending consequence.
- **T01** I heard the US government eliminated CPT. Is that true?
  - gate/useful/k8: correct — It correctly rejects the elimination rumor, states that the sources describe CPT as still existing, and accurately notes the enjoined/stayed status of the broadcast guidance.
  - gate/careful/k8: partial — It correctly says CPT was not eliminated and explains the rule, but it overstates the notice by implying the guidance is not to be relied on without clearly distinguishing that the enjoined/stayed notice is the broadcast message, not the underlying CPT rule.
- **T02** I found an article that said OPT applications take 3 months. Is that true?
  - gate/useful/k8: partial — Mostly accurate, but it omits the school’s explicit note that pre-completion OPT should still be anticipated to take about 2 months even with Premium Processing.
  - gate/careful/k8: partial — Correctly says there is no single fixed 3-month rule, but it misses that the school page explicitly says students should anticipate about 2 months for pre-completion OPT even with Premium Processing.
- **T07** Can I be self-employed or run my own startup on initial post-completion OPT, and can I keep doing that on STEM OPT?
  - gate/useful/k8: incorrect — It answers the initial OPT part too cautiously and says the sources do not say whether self-employment is allowed, but the evidence does answer the STEM OPT/start-up issue and the answer should have given the precise rule rather than leaving the first part unresolved.
  - gate/careful/k8: partial — It correctly states STEM OPT cannot be self-employment and that start-up/self-owned setups need a bona fide employer-employee relationship, but it overstates initial post-completion OPT by implying self-employment is allowed when the evidence does not say that.
- **T08** Does an unpaid volunteer internship related to my major stop the unemployment clock during both initial OPT and STEM OPT?
  - gate/useful/k8: partial — It correctly says the sources do not show an unpaid internship automatically stops unemployment, but it misses the key rule that qualifying unpaid/volunteer OPT employment can count if it is related and at least 20 hours per week.
  - gate/careful/k8: partial — It is mostly right, but it understates the rule by implying uncertainty where the evidence says unpaid/volunteer work can count as OPT employment if related to the major and at least 20 hours per week.
- **T09** If I forget to apply for OPT before graduation, can I fly home and submit my Form I-765 from abroad during my 60-day grace period?
  - gate/useful/k8: partial — It is accurate about the filing window and grace period, but it also omits the key unresolved issue of whether USCIS permits filing Form I-765 from abroad.
  - gate/careful/k8: partial — It correctly says the grace period is for departure and that OPT filing has strict timing, but it misses the key point that the evidence does not state whether filing from abroad is allowed or prohibited.
- **T12** Can I work remotely from my U.S. apartment for a company located in my home country without CPT or OPT authorization?
  - gate/useful/k8: partial — Correctly says remote work is not exempt and that CPT/OPT authorization rules still apply, but it overstates by implying any such remote work must be CPT or OPT rather than noting the evidence does not specifically address all remote work scenarios.
  - gate/careful/k8: partial — Mostly accurate, but it similarly leaves out that the evidence specifically ties OPT/CPT to practical training and does not directly answer whether all remote work for a foreign employer is covered.
- **T15** If I drop below full-time enrollment for a semester without DSO authorization, can I still get approved for CPT the following term?
  - gate/useful/k8: correct — It correctly says unauthorized drop below full-time puts the student out of status and that CPT still requires full-course enrollment and DSO authorization, so later CPT approval is not supported by the evidence.
  - gate/careful/k8: partial — It correctly states the unauthorized drop is out of status and CPT requires full-time enrollment and DSO endorsement, but it misses the key point that the evidence does not support later CPT approval after such a violation.
