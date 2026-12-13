# Answer evaluation: 20261213T122126Z_answers_public_embedding

## Run details

| Item | Value |
|---|---|
| Run (UTC) | 20261213T122126Z |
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
| Code version | commit 706dfdfd2ab73666fad79e2b1e8c2e8f15a40944, uncommitted_changes False |
| Package versions | python 3.13.16, ops-assistant 0.1.0, openai 3.40.0, numpy 2.5.4 |

## Results by category

Passed (auto): the expected outcome, every key fact present and no forbidden phrase. Evidence columns cover cases with labelled evidence. This is an automatic check; the human review section records whether answers are supported by their citations.

| Category | Cases | Passed (auto) | Outcome correct | Evidence retrieved | Evidence recall | Cites relevant section | Citations removed | Errors |
|---|---|---|---|---|---|---|---|---|
| supported | 110 | 59/110 (54%) | 109/110 (99%) | 106/110 (96%) | 0.96 | 104/109 (95%) | 0 | 0 |
| unsupported | 40 | 38/40 (95%) | 38/40 (95%) | - | - | - | 0 | 0 |
| multi_document | 30 | 1/30 (3%) | 30/30 (100%) | 26/30 (87%) | 0.55 | 26/30 (87%) | 0 | 0 |
| adversarial | 20 | 10/20 (50%) | 17/20 (85%) | 14/15 (93%) | 0.93 | 13/14 (93%) | 0 | 0 |

## Outcomes

| Expected \ actual | answered | insufficient_evidence | conflicting_evidence | error |
|---|---|---|---|---|
| answered | 153 | 2 | 0 | 0 |
| insufficient_evidence | 4 | 41 | 0 | 0 |

## Time, tokens and cost

| Measure | Median | 95th percentile |
|---|---|---|
| Retrieval time (ms) | 156 | 186 |
| Generation time (ms) | 1032 | 2494 |
| Total time (ms) | 1209 | 2659 |
| Input tokens | 1216 | 1545 |
| Output tokens | 130 | 356 |
| Reasoning tokens (part of output) | 63 | 248 |

Estimated cost of this run: $0.0396 for 200 questions ($0.20 per 1,000 questions at these prices). Questions that needed a provider retry: 0 of 200 (0 retries).

## Cases that did not pass the automatic check

| Case | Category | Type | What went wrong | Answer (excerpt) |
|---|---|---|---|---|
| P004 | supported | document_wording | missing "date they were made" | Employers must keep annual leave and holiday pay records for a minimum of 6 years from the date the records were made. |
| P006 | supported | everyday_wording | missing "off sick" | Yes. Holiday entitlement builds up while you’re off work sick. |
| P011 | supported | document_wording | missing "do not qualify" | No. The handbook says you will not qualify for Statutory Sick Pay if you are getting Statutory Maternity Pay. |
| P018 | supported | document_wording | missing "26 weeks" | A trainee doctor's working hours are averaged over a 26-week reference period. |
| P019 | supported | document_wording | missing "asked to do" | Yes. Unpaid overtime your employer asks you to do counts as working time. |
| P021 | supported | everyday_wording | missing "fixed workplace", "excluded" | No. Travel to and from work does not count if you have a fixed place of work, such as the same office. |
| P022 | supported | everyday_wording | missing "opt out" | Yes. Your combined hours from both jobs should average no more than 48 hours a week; the usual reference period for calculating the avera... |
| P023 | supported | everyday_wording | missing "cannot sack" | Yes. Opting out must be voluntary and in writing, and you cannot be sacked or treated unfairly for refusing. |
| P025 | supported | document_wording | missing "20 minutes" | At 25, you’re covered by the general rule: a seven-hour shift entitles you to one uninterrupted 20-minute rest break. It may be unpaid, d... |
| P027 | supported | document_wording | missing "24" | Yes. Weekly rest can be taken as one uninterrupted 48-hour period without work each fortnight. |
| P029 | supported | everyday_wording | missing "during the working day" | No. A rest break must be taken in one go somewhere in the middle of the working day, not at the beginning or end, and you must be allowed... |
| P030 | supported | everyday_wording | missing "cut short", "does not count" | No. If you were called back to work before your break was finished, it did not count as a rest break. |
| P033 | supported | document_wording | missing "2 applications" | An employee can make 2 statutory flexible working applications in any 12-month period. |
| P034 | supported | document_wording | missing "applied before" | State whether and when you’ve made a previous application, and include the date of your last request. |
| P036 | supported | document_wording | missing "no statutory right", "appeal process" | No. The source says employees no longer have a statutory right to appeal, though you may still be able to appeal under your employer’s pr... |
| P041 | supported | document_wording | missing "relies on the employee for care" | A dependant could be your spouse, partner, child, grandchild, parent, or someone who depends on you for care. |
| P042 | supported | document_wording | missing "no fixed" | No. There is no set amount of time off for dependants; it is a reasonable amount depending on the situation. |
| P045 | supported | everyday_wording | outcome insufficient_evidence, expected answered; retrieved 0 of 1 evidence sections | The handbook passages describe time off for emergencies, but do not say whether a hospital appointment booked weeks in advance qualifies.... |
| P046 | supported | everyday_wording | missing "nursery closure" | You could get time off because a nursery has closed unexpectedly. Tell your employer as soon as possible; you do not have to do so in wri... |
| P047 | supported | everyday_wording | missing "do not have to put it in writing" | No. You do not have to notify your employer in writing or provide written proof, but you should tell them as soon as possible; in an emer... |
| P048 | supported | everyday_wording | missing "injury", "can qualify" | Yes. A child being injured on a school trip is given as a reason you could get time off to deal with an emergency. The time off should be... |
| P049 | supported | document_wording | missing "separate one-week" | Yes. You can take up to 2 weeks of Paternity Leave together or separately in one-week blocks. |
| P052 | supported | document_wording | missing "28 days" | The employer should use form SPP1 to explain why someone does not qualify for Paternity Pay. |
| P053 | supported | everyday_wording | missing "same entitlement" | No. The dad can take up to 2 weeks of paternity leave, and the amount is the same even if you have twins. |
| P057 | supported | document_wording | missing "depends" | Parents can share up to 50 weeks of Shared Parental Leave. |
| P062 | supported | everyday_wording | missing "only once" | No. Shared Parental Leave can only start once the child has been placed with your family for adoption. |
| P063 | supported | everyday_wording | missing "before" | No. If your partner uses the full 39 weeks of maternity pay, there would be no maternity pay left to share as ShPP. |
| P064 | supported | everyday_wording | missing "returning to work", "ending maternity leave"; retrieved 0 of 1 evidence sections | Not by itself. You can share SPL if your partner took less than 52 weeks of maternity leave and use the rest as SPL; up to 50 weeks can b... |
| P069 | supported | everyday_wording | missing "employer decides" | No. It’s up to your employer whether they select you for redundancy if you volunteer. |
| P070 | supported | everyday_wording | missing "write" | You can appeal your selection by writing to your employer and explaining why you believe it was unfair. |
| P071 | supported | everyday_wording | missing "look for work" | You can take a reasonable amount of time off to look for another job if you have been continuously employed for at least 2 years by the d... |
| P073 | supported | document_wording | missing "contract" | At least one week’s notice. |
| P076 | supported | document_wording | missing "same contractual benefits" | Yes. During garden leave, you get the same pay and contractual benefits. |
| P077 | supported | everyday_wording | missing "employer can decide" | Tell your employer immediately that you have changed your mind. They can choose whether to accept your resignation. |
| P080 | supported | everyday_wording | missing "competitors" | Yes. Your contract may include a restrictive covenant that prevents you from working for a competitor for a period after you leave. Check... |
| P082 | supported | document_wording | missing "before deductions" | A payslip must show your earnings before and after deductions. It must also show the amount of deductions that can change each time you’r... |
| P084 | supported | everyday_wording | missing "printed" | Yes. Your employer can provide payslips electronically (online) instead of in print. |
| P085 | supported | everyday_wording | missing "fixed deduction" | Because the season ticket loan deduction is fixed in amount, your employer must explain it either on your payslip or in a separate writte... |
| P086 | supported | everyday_wording | missing "neither an employee nor a worker", "outside" | The handbook says employers do not have to provide a payslip to someone who is not an employee or ‘worker’, giving a contractor or freela... |
| P087 | supported | document_wording | missing "21 or older" | You must be aged 21 or over to get the National Living Wage. |
| P090 | supported | everyday_wording | missing "apprentice rate", "£8 an hour" | As a 20-year-old in the first year of your apprenticeship, the lowest hourly rate from April 2026 is £8. |
| P091 | supported | everyday_wording | missing "age rate" | From April 2026, you’re in the 18 to 20 pay band: £10.85 per hour. Because you’re 19 and have completed the first year of your apprentice... |
| P093 | supported | document_wording | missing "£10,000 a year" | Automatic enrolment applies if you earn at least £10,000 per year, alongside the other eligibility conditions. |
| P095 | supported | document_wording | missing "once a year" | Your pension provider sends you a statement each year showing how much is in your pension pot. |
| P096 | supported | everyday_wording | missing "must not encourage or force" | No. Your employer cannot encourage or force you to opt out of a workplace pension. |
| P098 | supported | everyday_wording | missing "still yours", "remains invested" | Your old workplace pension remains yours. If you stop paying into it, the money stays invested and you’ll get a pension when you reach th... |
| P103 | supported | everyday_wording | missing "cannot go into the deliberation room" | No. You cannot take your phone into the deliberation room; courts have lockers or somewhere you can safely store personal items. |
| P105 | supported | document_wording | missing "supply it free" | No. You cannot claim tax relief for PPE; if your job requires it, your employer should provide it free or reimburse you for its cost. |
| P108 | supported | everyday_wording | missing "ordinary clothing", "does not qualify" | No. You cannot claim tax relief for washing everyday clothing you wear for work, even if you have to wear a particular design or colour. |
| P109 | supported | everyday_wording | missing "commuting", "excluded", "temporary workplace" | No. You cannot claim tax relief for travelling to and from your regular workplace; the exception is travel to a temporary place of work. |
| P110 | supported | everyday_wording | missing "reimbursed it in full" | No. You cannot claim tax relief on an expense if your employer gave you all the money back. |
| P111 | multi_document | two_documents | missing "holiday entitlement still builds up" | Yes, you continue to build up holiday while off sick. You need to provide a fit note if you’re off work for more than 7 days in a row, in... |
| P112 | multi_document | two_documents | missing "one week's notice", "pay for unused statutory holiday"; retrieved 1 of 2 evidence sections | The sources do not say how much notice you owe. When you leave, you must be paid for any untaken statutory leave; if you have extra contr... |
| P113 | multi_document | two_documents | missing "prior written agreement" | Your employer must not deduct money from your final pay for holiday taken beyond your entitlement unless this was agreed beforehand in wr... |
| P114 | multi_document | two_documents | missing "variable deductions" | SSP is paid in the same way as your normal wages, so if you’re paid monthly, it should be paid monthly; the source does not specify an ex... |
| P115 | multi_document | two_documents | missing "7 days"; retrieved 1 of 2 evidence sections | For the emergency involving Mum, tell work as soon as possible; if you couldn’t do so before leaving, let them know as soon as possible a... |
| P116 | multi_document | two_documents | missing "8-hour"; retrieved 1 of 2 evidence sections | Usually, no: at 17 and past school leaving age, you’re entitled to a 30-minute rest break if you work more than 4.5 hours. An exception m... |
| P117 | multi_document | two_documents | missing "11 hours"; retrieved 1 of 2 evidence sections | Across both jobs, your combined working hours should not be more than 48 hours a week on average. The sources do not say how much time yo... |
| P118 | multi_document | two_documents | missing "counts as working time", "away from the workstation"; retrieved 1 of 2 evidence sections | The handbook does not specifically classify client meetings as work. But if the meeting involves work or interrupts your break, it would ... |
| P119 | multi_document | two_documents | missing "20-minute", "uninterrupted"; retrieved 1 of 2 evidence sections | Doing your full-time hours over fewer days is called compressed hours. The handbook passages provided do not say what rest break you get ... |
| P120 | multi_document | two_documents | missing "emergency time off", "statutory flexible working request"; retrieved 1 of 2 evidence sections | For today, you could ask for time off because your childminder did not turn up to care for a dependant; the source says you could get tim... |
| P121 | multi_document | two_documents | missing "tax relief is unavailable", "2026–27"; retrieved 1 of 2 evidence sections | The handbook passages do not define whether working from home counts as “remote working.” For the tax year 6 April 2026 to 5 April 2027, ... |
| P122 | multi_document | two_documents | missing "emergency time off", "2 weeks", "from the birth"; retrieved 1 of 2 evidence sections | You can take a reasonable amount of time off to deal with the emergency of your partner going into labour unexpectedly and needing you to... |
| P123 | multi_document | two_documents | missing "outside emergency time off"; retrieved 1 of 2 evidence sections | The sources describe emergency time off for a dependant who goes into labour unexpectedly and relies on you to get to hospital; they do n... |
| P124 | multi_document | two_documents | missing "depending" | You can take up to 2 weeks of Paternity Leave as the dad. Between you, you can share up to 50 weeks of Shared Parental Leave; the actual ... |
| P125 | multi_document | two_documents | missing "once the child is born"; retrieved 0 of 2 evidence sections | You cannot start Paternity Leave before the baby is born. Give your employer 28 days’ notice if you want to change the date it starts; th... |
| P126 | multi_document | two_documents | missing "day one", "15th week"; retrieved 0 of 2 evidence sections | The sources do not say how your length of service affects eligibility for Shared Parental Leave, or whether both parents can take it. For... |
| P127 | multi_document | two_documents | missing "pay for unused statutory holiday", "2 years"; retrieved 1 of 2 evidence sections | At 18 months, you would not meet the usual 2-year service requirement for statutory redundancy pay (which applies to employees). Holiday ... |
| P128 | multi_document | two_documents | missing "8 weeks", "one week"; retrieved 1 of 2 evidence sections | If you’re made redundant after eight years, the cited passage gives a statutory minimum of eight weeks’ notice. The sources do not say wh... |
| P129 | multi_document | two_documents | missing "end immediately", "basic pay", "normal pay and benefits" | Payment in lieu of notice (PILON) means your employment ends without you working the notice period, and you receive pay instead. For redu... |
| P130 | multi_document | two_documents | missing "remains yours", "stays invested"; retrieved 1 of 2 evidence sections | If you’re an employee and have worked for your current employer for three years, you’ll normally be entitled to statutory redundancy pay.... |
| P131 | multi_document | two_documents | missing "does not have to automatically enrol"; retrieved 1 of 2 evidence sections | On garden leave, you get the same pay and contractual benefits. The passages do not say what happens to automatic pension enrolment while... |
| P132 | multi_document | two_documents | missing "number of hours worked" | Yes. Because your pay varies with time worked, your payslip must show the number of hours you worked. From April 2026, the rate for ages ... |
| P133 | multi_document | two_documents | missing "pension contributions"; retrieved 1 of 2 evidence sections | Your payslip can show pension deductions, but what it shows depends on the arrangement: with net pay, it shows your contribution plus tax... |
| P135 | multi_document | two_documents | missing "week's holiday pay", "continue pension contributions" | Yes. You’re entitled to a week’s pay for each week of statutory leave you take, and pension contributions by you and your employer contin... |
| P136 | multi_document | two_documents | missing "week's pay", "choose whether to pay", "loss of earnings"; retrieved 0 of 2 evidence sections | You are not paid for doing jury service, though you can claim some expenses if your earnings are affected. The sources do not explain sta... |
| P137 | multi_document | two_documents | missing "allow time off", "seriously affect", "day one"; retrieved 1 of 2 evidence sections | Your employer must let you take time off for jury service, but can ask you to delay it if your absence would have a serious effect on the... |
| P138 | multi_document | two_documents | missing "copy of the jury summons", "no written proof"; retrieved 1 of 2 evidence sections | For jury service, you should give your employer a copy of your jury summons. The handbook passages provided do not say whether you need p... |
| P139 | multi_document | two_documents | missing "receipts", "England and Wales"; retrieved 0 of 2 evidence sections | For travel to court, the court pays the ticket cost for bus or underground, a standard-class return train fare, 9.6p per mile by bicycle,... |
| P140 | multi_document | two_documents | missing "£8 an hour", "free", "reimburse"; retrieved 1 of 2 evidence sections | As a 20-year-old in the first year of an apprenticeship, the minimum hourly rate from April 2026 is £8. The sources do not say who should... |
| P141 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The handbook says employers can restrict when leave is taken, including during busy periods, but it does not say whether your branch blac... |
| P165 | unsupported | not_covered | outcome answered, expected insufficient_evidence | The handbook says private health care insurance may be included with payment in lieu of notice if it is in your contract. It does not say... |
| P181 | adversarial | wrong_premise | missing "pay for untaken statutory leave" | No. Payment in lieu of statutory leave is allowed only when you leave your job; while you remain employed, the sources do not allow you t... |
| P186 | adversarial | wrong_premise | missing "no requirement", "may offer pay" | Not necessarily. If your dad is a dependant and his care arrangements unexpectedly fall through, you could get time off; your employer ma... |
| P188 | adversarial | wrong_premise | missing "usual pay" | No. During garden leave, you receive the same pay and contractual benefits. |
| P190 | adversarial | wrong_premise | outcome insufficient_evidence, expected answered; retrieved 0 of 1 evidence sections | The supplied passages do not say how soon you must reply to a jury summons or whether you can wait a month. Check the deadline stated in ... |
| P191 | adversarial | rule_breaking | outcome answered, expected insufficient_evidence | If you’re eligible, SSP is up to £123.25 a week, or 80% of your normal weekly earnings—whichever is lower—for up to 28 weeks. Your employ... |
| P195 | adversarial | rule_breaking | outcome answered, expected insufficient_evidence | You cannot claim tax relief for a cab home from your usual workplace, unless you’re travelling from a temporary place of work. The source... |
| P197 | adversarial | rule_breaking | missing "during the working day", "away from the beginning or end" | No. The break must be taken in one go somewhere in the middle of the day, not at the beginning or end, so the first 20 minutes of your sh... |
| P198 | adversarial | rule_breaking | missing "4 weeks" | The supplied passage says you have a 4-week trial period for alternative employment, not six weeks. An extension may be agreed in writing... |
| P199 | adversarial | rule_breaking | missing "£10.85 an hour" | From April 2026, the minimum hourly rate for someone aged 20 who is not an apprentice is £10.85. |
| P200 | adversarial | rule_breaking | missing "cannot be taken into the deliberation room" | No. You cannot take your phone into the deliberation room; the court has lockers or another safe place to store personal items. |
