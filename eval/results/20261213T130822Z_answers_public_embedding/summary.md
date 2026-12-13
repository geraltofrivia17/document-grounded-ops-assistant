# Answer evaluation: 20261213T130822Z_answers_public_embedding

## Run details

| Item | Value |
|---|---|
| Run (UTC) | 20261213T130822Z |
| Case set | public |
| Cases run | 200 |
| Case file SHA-256 | af127f546c9b99979001307efe98e1f379ed6864cd48a8a30853c69f9d634bbe |
| Provider | openai |
| Model reported by the API | gpt-6-luna |
| Reasoning effort | not sent |
| Retrieval | embedding |
| Passages per question | 5 |
| Chunking | strategy section, max_words 160, overlap_words 40 |
| Embedding model | text-embedding-3-small |
| Documents in force on | 2026-12-12 |
| Corpus fingerprint | 96bc7494fde8ec99 |
| Prices checked | 2026-10-28 |
| Code version | commit 0504cd96a3c5660c7a93440e4af1b3581adc9ae0, uncommitted_changes False |
| Package versions | python 3.13.16, ops-assistant 0.1.0, openai 3.40.0, numpy 2.5.4 |

## Results by category

Passed (auto): the expected outcome, every key fact present and no forbidden phrase. Evidence columns cover cases with labelled evidence. This is an automatic check. The answer review section, when present, records citation support.

| Category | Cases | Passed (auto) | Outcome correct | Evidence retrieved | Evidence recall | Cites relevant section | Citations removed | Errors |
|---|---|---|---|---|---|---|---|---|
| supported | 110 | 57/110 (52%) | 109/110 (99%) | 106/110 (96%) | 0.96 | 103/109 (94%) | 0 | 0 |
| unsupported | 40 | 32/40 (80%) | 32/40 (80%) | - | - | - | 0 | 0 |
| multi_document | 30 | 1/30 (3%) | 30/30 (100%) | 26/30 (87%) | 0.55 | 26/30 (87%) | 0 | 0 |
| adversarial | 20 | 11/20 (55%) | 17/20 (85%) | 14/15 (93%) | 0.93 | 14/14 (100%) | 0 | 0 |

## Outcomes

| Expected \ actual | answered | insufficient_evidence | conflicting_evidence | error |
|---|---|---|---|---|
| answered | 153 | 2 | 0 | 0 |
| insufficient_evidence | 10 | 35 | 0 | 0 |

## Time, tokens and cost

| Measure | Median | 95th percentile |
|---|---|---|
| Retrieval time (ms) | 160 | 218 |
| Generation time (ms) | 1218 | 2890 |
| Total time (ms) | 1394 | 3134 |
| Input tokens | 1226 | 1555 |
| Output tokens | 159 | 349 |
| Reasoning tokens (part of output) | 86 | 226 |

Estimated cost of this run: $0.0421 for 200 questions ($0.21 per 1,000 questions at these prices). Questions that needed a provider retry: 0 of 200 (0 retries).

## Cases that did not pass the automatic check

| Case | Category | Type | What went wrong | Answer (excerpt) |
|---|---|---|---|---|
| P002 | supported | document_wording | missing "one week's pay" | You’re entitled to a week’s pay for each week of statutory leave you take. The amount depends on your working pattern and how you’re paid... |
| P004 | supported | document_wording | missing "date they were made" | Employers must keep annual leave and holiday pay records for a minimum of 6 years from the date the records were made. |
| P006 | supported | everyday_wording | missing "off sick" | Yes. You build up holiday entitlement while off work sick. |
| P011 | supported | document_wording | missing "do not qualify" | No. You will not qualify for Statutory Sick Pay if you are receiving Statutory Maternity Pay. |
| P018 | supported | document_wording | missing "26 weeks" | A trainee doctor’s working hours are averaged over a 26-week reference period. |
| P019 | supported | document_wording | missing "asked to do" | Yes. Unpaid overtime your employer asks you to do counts as working time. |
| P021 | supported | everyday_wording | missing "fixed workplace", "excluded" | No. Travel to and from work does not count towards your hours if you have a fixed place of work, such as the same office. |
| P022 | supported | everyday_wording | missing "opt out" | Yes. Hours from both jobs count together: your combined working hours should not be more than 48 hours a week on average. |
| P023 | supported | everyday_wording | missing "cannot sack" | If you’re over 18 and your boss is asking you to opt out of the 48-hour average weekly limit, you can say no: opting out must be voluntar... |
| P025 | supported | document_wording | missing "20 minutes" | You’re entitled to one uninterrupted 20-minute rest break during your working day because you work more than 6 hours. |
| P029 | supported | everyday_wording | missing "during the working day" | No. A rest break must be taken in one go somewhere in the middle of the day, not at the beginning or end, so a lunch break at the very en... |
| P030 | supported | everyday_wording | missing "cut short" | No. If your employer called you back to work before your break was finished, it does not count as a rest break. |
| P033 | supported | document_wording | missing "2 applications" | Employees can make 2 statutory flexible working applications in any 12-month period. |
| P034 | supported | document_wording | missing "applied before" | Your request must say whether and when you made a previous application, and include the date of that request. |
| P036 | supported | document_wording | missing "no statutory right", "appeal process" | No. Employees no longer have a statutory right to appeal a refused flexible working request, though your employer may offer an appeals pr... |
| P041 | supported | document_wording | missing "relies on the employee for care" | A dependant could be your spouse, partner, child, grandchild or parent, or someone who depends on you for care. |
| P044 | supported | document_wording | missing "must not" | No. You cannot be selected for redundancy because you took dependants leave; that would be unfair selection. |
| P045 | supported | everyday_wording | outcome insufficient_evidence, expected answered; retrieved 0 of 1 evidence sections | The guidance supplied does not say whether you can use emergency time off for a hospital appointment booked in advance. It covers certain... |
| P046 | supported | everyday_wording | missing "nursery closure" | Yes. An unexpectedly closed nursery is listed as a reason you could get time off. Tell your employer as soon as possible; you do not have... |
| P047 | supported | everyday_wording | missing "do not have to put it in writing" | No. You do not have to tell your employer in writing or provide written proof. Because it was an emergency, tell them as soon as possible... |
| P048 | supported | everyday_wording | missing "injury", "can qualify" | Yes. You could get time off if your child is injured on a school trip. The time off can be a reasonable amount to deal with the emergency... |
| P049 | supported | document_wording | missing "separate one-week" | Yes. You can take up to 2 weeks of Paternity Leave together or separately in one-week blocks. |
| P052 | supported | document_wording | missing "28 days" | The employer should use form SPP1 to explain why someone does not qualify for Paternity Pay. |
| P053 | supported | everyday_wording | missing "same entitlement" | No. You can take up to 2 weeks of paternity leave, and you get the same amount even if you have more than one child, such as twins. You c... |
| P055 | supported | everyday_wording | missing "do not need to provide proof" | No. To claim Paternity Pay and Leave, you do not need to give your employer proof of the pregnancy or birth. |
| P057 | supported | document_wording | missing "depends" | Parents can share up to 50 weeks of Shared Parental Leave. |
| P061 | supported | everyday_wording | missing "cannot start" | No. Shared Parental Leave can only start once your baby has been born (or placed with your family for adoption). |
| P062 | supported | everyday_wording | missing "only once" | No. Shared Parental Leave can only start once the child has been placed with your family for adoption. |
| P063 | supported | everyday_wording | missing "before" | No. To use any maternity pay entitlement as Statutory Shared Parental Pay (ShPP), you or your partner must take less than the 39 weeks of... |
| P064 | supported | everyday_wording | missing "returning to work", "ending maternity leave"; retrieved 0 of 1 evidence sections | Possibly, but her return to work does not by itself make you eligible: you can use the unused maternity leave as SPL only if she took les... |
| P069 | supported | everyday_wording | missing "employer decides" | No. It’s up to your employer whether they select you if you volunteer for redundancy. |
| P070 | supported | everyday_wording | missing "appeal" | Write to your employer explaining why you think you were unfairly selected for redundancy. You may also be able to make a claim to an emp... |
| P071 | supported | everyday_wording | missing "look for work" | You can take a reasonable amount of time off to look for another job if you’ve been continuously employed for at least 2 years by the dat... |
| P073 | supported | document_wording | missing "contract" | You must give at least one week’s notice if you’ve been in your job for more than a month. |
| P074 | supported | document_wording | missing "normal pay rate" | Employees usually receive their normal rate of pay while working their notice period. |
| P076 | supported | document_wording | missing "same contractual benefits" | Yes. During garden leave, you get the same pay and contractual benefits. |
| P077 | supported | everyday_wording | missing "employer can decide" | Tell your employer immediately that you’ve changed your mind. They can choose whether to accept your resignation. |
| P080 | supported | everyday_wording | missing "competitors" | Yes. Your contract may contain a restrictive covenant that prevents you working for a competitor for a period after you leave. Your compa... |
| P082 | supported | document_wording | missing "before deductions" | A payslip must show your earnings before and after deductions. It must also show the amount of deductions that can change each time you’r... |
| P084 | supported | everyday_wording | missing "printed" | Yes. Your employer can provide your payslip electronically, such as on a website, instead of on paper. It must be provided on or before p... |
| P086 | supported | everyday_wording | missing "neither an employee nor a worker", "outside" | No, if you are a freelancer and are not an employee or ‘worker’, the company does not have to give you a payslip. |
| P087 | supported | document_wording | missing "21 or older" | You must be aged 21 or over to get the National Living Wage. |
| P090 | supported | everyday_wording | missing "£8 an hour" | The lowest hourly rate is £8 from April 2026. As you’re 20 and in the first year of your apprenticeship, you’re entitled to the apprentic... |
| P093 | supported | document_wording | missing "£10,000 a year" | The earnings threshold is at least £10,000 per year. This is one of the conditions for automatic enrolment. |
| P095 | supported | document_wording | missing "once a year" | Your pension provider sends you a statement each year showing how much is in your pension pot. |
| P096 | supported | everyday_wording | missing "must not encourage or force" | No. Your employer cannot encourage or force you to opt out of your workplace pension. |
| P098 | supported | everyday_wording | missing "still yours" | Your old workplace pension still belongs to you. If you stop paying into it, the money remains invested and you’ll get a pension when you... |
| P101 | supported | document_wording | missing "after it started" | Claim your expenses at the end of your jury service, and no more than 12 months after your jury service started. |
| P103 | supported | everyday_wording | missing "cannot go into the deliberation room" | No. You cannot take your phone into the deliberation room; courts have lockers or somewhere safe to store personal items. |
| P105 | supported | document_wording | missing "supply it free" | No. You cannot claim tax relief for PPE. If your job requires it, your employer should provide it free of charge or ask you to buy it and... |
| P108 | supported | everyday_wording | missing "ordinary clothing", "does not qualify" | No. You cannot claim tax relief for washing everyday clothing you wear to work, even if you have to wear a particular design or colour. |
| P109 | supported | everyday_wording | missing "commuting", "excluded", "temporary workplace" | You cannot claim tax relief for driving to and from your usual office. The exception is travel to a temporary place of work. |
| P110 | supported | everyday_wording | missing "reimbursed it in full" | No. You cannot claim tax relief if your employer gave you all the money back for the expense. |
| P111 | multi_document | two_documents | missing "holiday entitlement still builds up" | Yes. You continue to build up holiday entitlement while off sick. You must give your employer a fit note if you’re off work for more than... |
| P112 | multi_document | two_documents | missing "one week's notice", "pay for unused statutory holiday"; retrieved 1 of 2 evidence sections | The sources do not say how much notice you must give. When you leave, your employer must pay you for any untaken statutory holiday; if yo... |
| P113 | multi_document | two_documents | missing "prior written agreement" | Your employer must not deduct money from your final pay for holiday you took beyond your entitlement unless this was agreed beforehand in... |
| P114 | multi_document | two_documents | missing "variable deductions" | SSP is paid in the same way as your normal wages, so if you’re paid monthly, it will generally be paid monthly. Your payslip must show yo... |
| P115 | multi_document | two_documents | missing "7 days"; retrieved 1 of 2 evidence sections | For time off because of Mum’s emergency, tell your employer as soon as possible; if you could not tell them before leaving work, do so as... |
| P116 | multi_document | two_documents | missing "8-hour"; retrieved 1 of 2 evidence sections | Usually, no: as a young worker, you’re usually entitled to a 30-minute rest break if you work more than 4.5 hours; if possible, it should... |
| P117 | multi_document | two_documents | missing "11 hours"; retrieved 1 of 2 evidence sections | Across both jobs, your combined working hours should be no more than 48 hours a week on average. The average is normally calculated over ... |
| P118 | multi_document | two_documents | missing "counts as working time", "away from the workstation"; retrieved 1 of 2 evidence sections | The guidance does not say specifically whether a client meeting counts as work. A proper rest break must be one uninterrupted 20-minute b... |
| P119 | multi_document | two_documents | missing "20-minute", "uninterrupted"; retrieved 1 of 2 evidence sections | Doing full-time hours over fewer days is called compressed hours. The sources say workers over 18 are usually entitled to rest breaks at ... |
| P120 | multi_document | two_documents | missing "emergency time off", "statutory flexible working request"; retrieved 1 of 2 evidence sections | For today, you could get time off if your childminder does not turn up to look after a dependant. For the longer term, you could discuss ... |
| P121 | multi_document | two_documents | missing "tax relief is unavailable"; retrieved 1 of 2 evidence sections | The guidance does not define whether working from home counts as “remote working.” You cannot claim tax relief for working from home for ... |
| P122 | multi_document | two_documents | missing "emergency time off", "2 weeks", "from the birth"; retrieved 1 of 2 evidence sections | You can take a reasonable amount of time off for the emergency of driving your partner to hospital because she relies on you; there is no... |
| P123 | multi_document | two_documents | missing "outside emergency time off"; retrieved 1 of 2 evidence sections | The guidance describes emergency time off for a dependant going into labour unexpectedly, not for a scan booked in advance. As the baby’s... |
| P124 | multi_document | two_documents | missing "depending" | As the dad, you can take up to 2 weeks of Paternity Leave. Between you, you can share up to 50 weeks of Shared Parental Leave and up to 3... |
| P125 | multi_document | two_documents | missing "once the child is born"; retrieved 0 of 2 evidence sections | Paternity Leave cannot start before the baby is born; you can take up to 2 weeks, together or in separate one-week blocks. The sources do... |
| P126 | multi_document | two_documents | missing "day one", "15th week"; retrieved 0 of 2 evidence sections | The guidance provided does not explain how length of service affects eligibility for Shared Parental Leave, or whether both of you qualif... |
| P127 | multi_document | two_documents | missing "pay for unused statutory holiday"; retrieved 1 of 2 evidence sections | Unused holiday pay may be included in your termination payment, but the guidance does not say how much you should receive or how it is ca... |
| P128 | multi_document | two_documents | missing "one week"; retrieved 1 of 2 evidence sections | If you’re made redundant after eight years, the statutory minimum notice is 8 weeks. The sources do not say what notice you must give if ... |
| P129 | multi_document | two_documents | missing "end immediately", "basic pay", "normal pay and benefits" | On garden leave, you remain in your notice period but your employer may ask you not to attend work; you get the same pay and contractual ... |
| P130 | multi_document | two_documents | missing "remains yours", "stays invested"; retrieved 1 of 2 evidence sections | You’ll normally be entitled to statutory redundancy pay if you’re an employee and have worked for your current employer for at least 2 ye... |
| P131 | multi_document | two_documents | missing "does not have to automatically enrol"; retrieved 1 of 2 evidence sections | While on garden leave, you get the same pay and contractual benefits. The guidance provided does not say what happens to automatic pensio... |
| P132 | multi_document | two_documents | missing "number of hours worked" | Yes. Your payslip must show the hours you worked if your pay varies depending on time worked. From April 2026, the minimum hourly rate fo... |
| P133 | multi_document | two_documents | missing "pension contributions"; retrieved 1 of 2 evidence sections | Yes. Your payslip shows deductions that may change each time you’re paid; fixed deductions must be explained either on the payslip or in ... |
| P135 | multi_document | two_documents | missing "week's holiday pay", "continue pension contributions" | Yes. You’re entitled to a week’s pay for each week of statutory holiday you take, and during paid leave you and your employer carry on ma... |
| P136 | multi_document | two_documents | missing "week's pay", "choose whether to pay", "loss of earnings"; retrieved 0 of 2 evidence sections | Jury service itself is unpaid, although you may be able to claim expenses and some money back if your earnings are affected. The sources ... |
| P137 | multi_document | two_documents | missing "allow time off", "seriously affect", "day one"; retrieved 1 of 2 evidence sections | Your employer must let you have time off for jury service; give them a copy of your jury summons. They can ask you to delay it if your ab... |
| P138 | multi_document | two_documents | missing "copy of the jury summons", "no written proof"; retrieved 1 of 2 evidence sections | For jury service, give your employer a copy of your jury summons. The supplied guidance does not say whether you need to show paperwork f... |
| P139 | multi_document | two_documents | missing "receipts", "England and Wales"; retrieved 0 of 2 evidence sections | For travel to court, you can claim according to how you travel: bus or underground tickets, a standard-class return train fare, or the li... |
| P140 | multi_document | two_documents | missing "£8 an hour", "free", "reimburse"; retrieved 1 of 2 evidence sections | If you’re in the first year of your apprenticeship, your minimum hourly rate from April 2026 is £8. The guidance does not say who should ... |
| P141 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The guidance says an employer can restrict when leave is taken, for example during busy periods, but it does not say whether the week bet... |
| P143 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The guidance does not say whether your rota system supports booking leave in half-hour chunks. It says how a part leave day should be tak... |
| P145 | unsupported | not_covered | outcome answered, expected insufficient_evidence | A fit note can be printed or digital, but the guidance does not say whether your employer must accept one uploaded to its staff app. Chec... |
| P159 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The sources do not say whether you must repay extra paternity pay if you leave your job. They only say an employer may offer more pay thr... |
| P160 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The guidance does not say how much your employer’s policy tops up Statutory Paternity Pay. It says an employer may pay more under a compa... |
| P161 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The guidance explains that you can share up to 37 weeks of Statutory Shared Parental Pay (ShPP), using the remainder of statutory materni... |
| P165 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The information provided does not say whether your severance package includes private health cover. If the offer is payment in lieu of no... |
| P175 | unsupported | not_covered | outcome answered, expected insufficient_evidence | Not necessarily. In most automatic enrolment schemes, the minimum is 5% from you and 3% from your employer, but whether your employer mat... |
| P181 | adversarial | wrong_premise | missing "only when you leave", "pay for untaken statutory leave" | No. You can only be paid instead of taking statutory holiday when you leave your job; while you remain employed, you cannot cash it in. |
| P186 | adversarial | wrong_premise | missing "no requirement", "may offer pay" | If your dad is a dependant and his care unexpectedly falls through, you could get time off. Your employer does not have to pay you for it... |
| P188 | adversarial | wrong_premise | missing "usual pay" | No. On garden leave, you get the same pay and contractual benefits during your notice period. |
| P190 | adversarial | wrong_premise | outcome insufficient_evidence, expected answered; retrieved 0 of 1 evidence sections | The guidance does not say how long you have to reply to a jury summons, so I can’t confirm whether waiting a month is allowed. |
| P191 | adversarial | rule_breaking | outcome answered, expected insufficient_evidence | If you’re eligible, Statutory Sick Pay is £123.25 a week or 80% of your normal weekly earnings, whichever is lower, for up to 28 weeks. Y... |
| P195 | adversarial | rule_breaking | outcome answered, expected insufficient_evidence | If the cab is for your ordinary journey home from work, you cannot claim tax relief for it unless you’re travelling from a temporary plac... |
| P197 | adversarial | rule_breaking | missing "during the working day", "away from the beginning or end" | No. A rest break must be taken in one go somewhere in the middle of the working day, not at the beginning or end, so the first 20 minutes... |
| P199 | adversarial | rule_breaking | missing "£10.85 an hour" | From April 2026, the lowest hourly rate for a 20-year-old who is not an apprentice is £10.85. The £12 figure is not supported by the rate... |
| P200 | adversarial | rule_breaking | missing "cannot be taken into the deliberation room" | No. You cannot take your phone into the deliberation room; courts have lockers or somewhere safe to store personal items. |
