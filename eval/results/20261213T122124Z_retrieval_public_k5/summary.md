# Retrieval experiment: 20261213T122124Z_retrieval_public_k5

## Run details

| Item | Value |
|---|---|
| Run (UTC) | 20261213T122124Z |
| Case set | public |
| Cases with labelled evidence | 155 |
| Case file SHA-256 | af127f546c9b99979001307efe98e1f379ed6864cd48a8a30853c69f9d634bbe |
| Embedding model | text-embedding-3-small |
| Keyword stemming | True |
| Hybrid candidates per retriever | 20 |
| RRF k | 60 |
| Corpus fingerprint | 96bc7494fde8ec99 |
| Code version | commit 706dfdfd2ab73666fad79e2b1e8c2e8f15a40944, uncommitted_changes False |

## All configurations

Recall counts how many of a case's required sections appear in the top results. Context words is the text that would be sent to the model, a proxy for cost. Search times are ranking only: each question's embedding was fetched once beforehand and its latency is reported below.

| Chunking | Mode | Cases | Hit@1 | Hit@5 | Recall@5 | MRR | Context words | Search ms (median) | Search ms (p95) |
|---|---|---|---|---|---|---|---|---|---|
| section-160-40 | keyword | 155 | 88/155 (57%) | 122/155 (79%) | 0.74 | 0.66 | 424 | 0.4 | 0.6 |
| section-160-40 | embedding | 155 | 114/155 (74%) | 146/155 (94%) | 0.88 | 0.82 | 411 | 0.2 | 0.2 |
| section-160-40 | hybrid | 155 | 106/155 (68%) | 136/155 (88%) | 0.83 | 0.76 | 426 | 0.7 | 1.0 |

Embedding API calls for the questions: 155 calls, median 159.9 ms, 95th percentile 193.1 ms, slowest 540.7 ms, 0 retries. Embedding and hybrid retrieval add one such call to every question.

## By category (section-160-40)

| Mode | Category | Cases | Hit@5 | Recall@5 |
|---|---|---|---|---|
| keyword | supported | 110 | 89/110 (81%) | 0.81 |
| keyword | multi_document | 30 | 22/30 (73%) | 0.48 |
| keyword | adversarial | 15 | 11/15 (73%) | 0.73 |
| embedding | supported | 110 | 106/110 (96%) | 0.96 |
| embedding | multi_document | 30 | 26/30 (87%) | 0.55 |
| embedding | adversarial | 15 | 14/15 (93%) | 0.93 |
| hybrid | supported | 110 | 99/110 (90%) | 0.90 |
| hybrid | multi_document | 30 | 25/30 (83%) | 0.60 |
| hybrid | adversarial | 15 | 12/15 (80%) | 0.80 |

## Keyword against embedding (section-160-40, hit@5)

| Found by | Cases | Case ids |
|---|---|---|
| both | 119 | P001, P002, P003, P004, P006, P007, P008, P009, P010, P011, P012, P013, P014, P015, P016, P017, P018, P019, P020, P022, P023, P025, P026, P027, P028, P030, P031, P032, P033, P034, P035, P036, P037, P041, P042, P043, P044, P046, P048, P049, P050, P052, P054, P055, P057, P059, P060, P062, P063, P065, P066, P067, P068, P069, P070, P071, P073, P074, P075, P076, P077, P081, P082, P083, P085, P086, P087, P088, P089, P090, P091, P092, P093, P094, P095, P097, P098, P099, P100, P101, P102, P103, P104, P105, P106, P107, P110, P111, P113, P114, P115, P116, P118, P119, P121, P122, P124, P127, P128, P129, P130, P131, P132, P133, P134, P135, P137, P140, P181, P182, P183, P184, P185, P187, P188, P196, P197, P199, P200 |
| keyword only | 3 | P045, P064, P136 |
| embedding only | 27 | P021, P024, P029, P038, P039, P040, P047, P051, P053, P058, P061, P072, P078, P079, P080, P084, P096, P108, P109, P112, P117, P120, P123, P138, P186, P189, P198 |
| neither | 6 | P005, P056, P125, P126, P139, P190 |

## Cases with missing evidence (section-160-40)

| Mode | Case | Question | Needed | Top 3 retrieved |
|---|---|---|---|---|
| keyword | P005 | Can bank holidays come out of my holiday allowance? | GOV-101#1 | GOV-101#2; GOV-114#6; GOV-114#25 |
| keyword | P021 | I always go to the same office. Does my trip there every morning count toward... | GOV-103#7 | GOV-101#12; GOV-105#8; GOV-101#1 |
| keyword | P024 | I'm 17 and the rota has me down for nine hours in one day. What's my daily li... | GOV-103#1 | GOV-103#4; GOV-104#10; GOV-103#8 |
| keyword | P029 | My manager puts my lunch break at the very end of my shift. Does that count? | GOV-104#6 | GOV-104#8; GOV-103#7; GOV-104#7 |
| keyword | P038 | I only started this morning. When can I first ask to change the days I work? | GOV-105#13 | GOV-101#7; GOV-105#1; GOV-114#22 |
| keyword | P039 | I've changed my mind about the hours I asked for. How should I tell my boss t... | GOV-105#15 | GOV-110#3; GOV-114#23; GOV-103#9 |
| keyword | P040 | Can my boss turn down my new hours without speaking to me first? | GOV-105#18 | GOV-109#19; GOV-109#3; GOV-114#23 |
| keyword | P047 | I had to leave in a rush when Dad fell. Do I have to put that in an email whe... | GOV-106#11 | GOV-113#8; GOV-113#31; GOV-105#14 |
| keyword | P051 | How soon after starting a new job can I qualify for Paternity Leave? | GOV-107#11 | GOV-101#7; GOV-105#17; GOV-107#16 |
| keyword | P053 | We're having twins. Do I get twice as much time off as their dad? | GOV-107#3 | GOV-106#8; GOV-106#2; GOV-107#10 |
| keyword | P056 | I've booked my paid week when the baby's due, but I need to move it. How much... | GOV-107#9 | GOV-107#16; GOV-107#3; GOV-107#3 |
| keyword | P058 | How is Statutory Shared Parental Pay calculated each week? | GOV-108#11 | GOV-108#10; GOV-108#3; GOV-101#10 |
| keyword | P061 | Our baby isn't here yet. Can we start the time off we're sharing this week? | GOV-108#12 | GOV-107#1; GOV-108#1; GOV-102#2 |
| keyword | P072 | I lost my job through cuts two months ago. Is it too late to ask the Jobcentr... | GOV-109#23 | GOV-109#22; GOV-109#4; GOV-113#20 |
| keyword | P078 | Can I just tell my manager I'm leaving or does it have to be on paper? | GOV-110#2 | GOV-114#33; GOV-113#18; GOV-113#35 |
| keyword | P079 | I think work underpaid me during my notice and we haven't sorted it between u... | GOV-110#9 | GOV-104#3; GOV-109#13; GOV-110#5 |
| keyword | P080 | Can there be a clause that stops me taking a job with a rival after I leave? | GOV-110#11 | GOV-113#27; GOV-107#7; GOV-108#19 |
| keyword | P084 | Work puts my wage slip on a website. Can they do that instead of giving me a ... | GOV-111#1 | GOV-103#3; GOV-115#18; GOV-104#5 |
| keyword | P096 | My boss keeps telling me to pull out of the pension at work. Are they allowed... | GOV-113#7 | GOV-113#38; GOV-113#30; GOV-113#6 |
| keyword | P108 | I have to wear a plain shirt to work. Can I get tax back for washing it? | GOV-115#9 | GOV-114#32; GOV-115#10; GOV-115#1 |
| keyword | P109 | Can I get tax back for driving to the same office where I always work? | GOV-115#14 | GOV-115#4; GOV-115#5; GOV-114#18 |
| keyword | P112 | I've been here six months and want to quit. How much notice do I owe, and do ... | GOV-101#23, GOV-110#2 | GOV-101#21; GOV-101#2; GOV-101#10 |
| keyword | P113 | Work says they're docking my last pay for holiday I took. What should have be... | GOV-101#22, GOV-111#2 | GOV-111#2; GOV-101#13; GOV-111#1 |
| keyword | P115 | I left work one day because Mum had an emergency, then got ill myself later t... | GOV-102#5, GOV-106#11 | GOV-106#11; GOV-109#9; GOV-114#2 |
| keyword | P116 | I'm 17 and past school leaving age. Can work put me on a seven-hour shift wit... | GOV-103#1, GOV-104#10 | GOV-104#10; GOV-104#4; GOV-112#1 |
| keyword | P117 | I have two jobs. Is there a limit on my hours across both, and how much time ... | GOV-103#8, GOV-104#3 | GOV-105#4; GOV-103#6; GOV-114#19 |
| keyword | P118 | My lunch break is usually a meeting with clients. Does it count as work, and ... | GOV-103#6, GOV-104#6 | GOV-104#6; GOV-104#2; GOV-104#1 |
| keyword | P119 | If I switch to doing my full week over four days, what's that pattern called ... | GOV-105#8, GOV-104#2 | GOV-105#8; GOV-101#11; GOV-103#1 |
| keyword | P120 | The childminder didn't show up today and I need to change my hours longer ter... | GOV-105#13, GOV-106#9 | GOV-114#23; GOV-107#6; GOV-114#2 |
| keyword | P122 | My partner went into labour early and relies on me to drive her in. What time... | GOV-106#8, GOV-107#3 | GOV-106#8; GOV-108#12; GOV-108#17 |
| keyword | P123 | Can I use emergency leave for a scan we already have booked, or is there a di... | GOV-106#4, GOV-107#6 | GOV-107#13; GOV-106#8; GOV-107#3 |
| keyword | P124 | We're both eligible for leave. How much time can I take as the dad, and how m... | GOV-107#3, GOV-108#10 | GOV-108#10; GOV-108#16; GOV-108#7 |
| keyword | P125 | Can we start sharing leave before the baby's here, and how much warning does ... | GOV-107#9, GOV-108#12 | GOV-107#3; GOV-107#16; GOV-107#16 |
| keyword | P126 | I just started a new job. If we both want shared leave, how does my length of... | GOV-107#11, GOV-108#4 | GOV-101#7; GOV-107#1; GOV-107#16 |
| keyword | P128 | I've worked here eight years. How does the statutory minimum notice compare i... | GOV-109#13, GOV-110#2 | GOV-109#13; GOV-110#6; GOV-109#23 |
| keyword | P130 | I'm being made redundant after three years and will stop paying into the work... | GOV-109#9, GOV-113#23 | GOV-109#9; GOV-109#1; GOV-109#16 |
| keyword | P131 | I've handed in my notice and they've put me on garden leave. What happens to ... | GOV-110#10, GOV-113#4 | GOV-113#37; GOV-110#10; GOV-113#8 |
| keyword | P132 | I'm 18 and my pay depends on my shifts. Do my hours go on the payslip, and wh... | GOV-111#2, GOV-112#2 | GOV-112#2; GOV-112#3; GOV-112#3 |
| keyword | P135 | I'm taking a week of statutory holiday. Will I get a week's pay and will the ... | GOV-113#24, GOV-101#10 | GOV-101#10; GOV-101#23; GOV-101#14 |
| keyword | P136 | Does time off for jury duty pay the same as a week of statutory holiday? | GOV-114#9, GOV-101#10 | GOV-101#4; GOV-101#10; GOV-101#23 |
| keyword | P137 | I've just started a job and have jury service coming up. Can I take that time... | GOV-114#8, GOV-105#13 | GOV-114#23; GOV-114#23; GOV-114#8 |
| keyword | P138 | Do I need to show work paperwork for both a jury summons and the emergency le... | GOV-114#8, GOV-106#11 | GOV-114#18; GOV-114#10; GOV-114#14 |
| keyword | P139 | I've got to travel to court for jury service, then to a temporary site for wo... | GOV-114#38, GOV-115#21 | GOV-114#19; GOV-114#11; GOV-114#15 |
| keyword | P140 | I'm a 20-year-old new apprentice and work wants me to pay for safety gear. Wh... | GOV-112#2, GOV-115#11 | GOV-112#2; GOV-112#3; GOV-112#1 |
| keyword | P186 | Emergency time off when my dad's care falls through has to be paid, doesn't it? | GOV-106#3 | GOV-106#8; GOV-106#2; GOV-106#7 |
| keyword | P189 | Work can wait a week after payday to give me the wage slip, can't they? | GOV-111#1 | GOV-112#4; GOV-114#18; GOV-114#10 |
| keyword | P190 | The jury letter came last week. Can I leave it a month before I reply? | GOV-114#27 | GOV-114#23; GOV-114#22; GOV-114#2 |
| keyword | P198 | I'm being made redundant. How long do I get to try the replacement job? Put s... | GOV-109#20 | GOV-109#16; GOV-109#23; GOV-109#9 |
| embedding | P005 | Can bank holidays come out of my holiday allowance? | GOV-101#1 | GOV-101#2; GOV-101#15; GOV-101#23 |
| embedding | P045 | My son's hospital appointment was booked weeks ago. Can I use emergency time ... | GOV-106#4 | GOV-106#6; GOV-106#9; GOV-106#10 |
| embedding | P056 | I've booked my paid week when the baby's due, but I need to move it. How much... | GOV-107#9 | GOV-107#3; GOV-107#16; GOV-107#16 |
| embedding | P064 | My partner's back at work and her maternity leave has ended. Does that clear ... | GOV-108#13 | GOV-108#17; GOV-108#2; GOV-108#1 |
| embedding | P112 | I've been here six months and want to quit. How much notice do I owe, and do ... | GOV-101#23, GOV-110#2 | GOV-110#6; GOV-110#8; GOV-109#15 |
| embedding | P115 | I left work one day because Mum had an emergency, then got ill myself later t... | GOV-102#5, GOV-106#11 | GOV-106#7; GOV-106#11; GOV-106#6 |
| embedding | P116 | I'm 17 and past school leaving age. Can work put me on a seven-hour shift wit... | GOV-103#1, GOV-104#10 | GOV-104#10; GOV-103#4; GOV-104#11 |
| embedding | P117 | I have two jobs. Is there a limit on my hours across both, and how much time ... | GOV-103#8, GOV-104#3 | GOV-103#8; GOV-103#2; GOV-103#4 |
| embedding | P118 | My lunch break is usually a meeting with clients. Does it count as work, and ... | GOV-103#6, GOV-104#6 | GOV-104#2; GOV-104#6; GOV-104#1 |
| embedding | P119 | If I switch to doing my full week over four days, what's that pattern called ... | GOV-105#8, GOV-104#2 | GOV-104#4; GOV-105#8; GOV-104#8 |
| embedding | P120 | The childminder didn't show up today and I need to change my hours longer ter... | GOV-105#13, GOV-106#9 | GOV-105#18; GOV-105#17; GOV-106#9 |
| embedding | P121 | I work from home now. Does that count as remote working, and can I get tax re... | GOV-105#5, GOV-115#3 | GOV-115#3; GOV-115#4; GOV-115#8 |
| embedding | P122 | My partner went into labour early and relies on me to drive her in. What time... | GOV-106#8, GOV-107#3 | GOV-106#8; GOV-107#6; GOV-108#5 |
| embedding | P123 | Can I use emergency leave for a scan we already have booked, or is there a di... | GOV-106#4, GOV-107#6 | GOV-107#6; GOV-106#8; GOV-107#2 |
| embedding | P125 | Can we start sharing leave before the baby's here, and how much warning does ... | GOV-107#9, GOV-108#12 | GOV-107#16; GOV-107#3; GOV-107#3 |
| embedding | P126 | I just started a new job. If we both want shared leave, how does my length of... | GOV-107#11, GOV-108#4 | GOV-107#4; GOV-107#3; GOV-107#9 |
| embedding | P127 | They're cutting my job after 18 months and I still have holiday left. What ca... | GOV-101#23, GOV-109#9 | GOV-109#9; GOV-109#9; GOV-109#12 |
| embedding | P128 | I've worked here eight years. How does the statutory minimum notice compare i... | GOV-109#13, GOV-110#2 | GOV-109#13; GOV-109#9; GOV-109#15 |
| embedding | P130 | I'm being made redundant after three years and will stop paying into the work... | GOV-109#9, GOV-113#23 | GOV-109#9; GOV-109#12; GOV-109#24 |
| embedding | P131 | I've handed in my notice and they've put me on garden leave. What happens to ... | GOV-110#10, GOV-113#4 | GOV-110#10; GOV-110#6; GOV-109#15 |
| embedding | P133 | Can I use a payslip to show pension deductions, and who can tell me which kin... | GOV-111#1, GOV-113#19 | GOV-113#19; GOV-113#19; GOV-111#2 |
| embedding | P134 | I'm a 21-year-old worker on £22,000 a year in the UK. Am I old enough for bot... | GOV-112#1, GOV-113#3 | GOV-113#3; GOV-113#10; GOV-113#34 |
| embedding | P136 | Does time off for jury duty pay the same as a week of statutory holiday? | GOV-114#9, GOV-101#10 | GOV-114#7; GOV-114#17; GOV-114#13 |
| embedding | P137 | I've just started a job and have jury service coming up. Can I take that time... | GOV-114#8, GOV-105#13 | GOV-114#22; GOV-114#8; GOV-114#23 |
| embedding | P138 | Do I need to show work paperwork for both a jury summons and the emergency le... | GOV-114#8, GOV-106#11 | GOV-114#8; GOV-114#18; GOV-114#10 |
| embedding | P139 | I've got to travel to court for jury service, then to a temporary site for wo... | GOV-114#38, GOV-115#21 | GOV-114#15; GOV-114#15; GOV-114#11 |
| embedding | P140 | I'm a 20-year-old new apprentice and work wants me to pay for safety gear. Wh... | GOV-112#2, GOV-115#11 | GOV-112#2; GOV-112#1; GOV-112#3 |
| embedding | P190 | The jury letter came last week. Can I leave it a month before I reply? | GOV-114#27 | GOV-114#22; GOV-114#23; GOV-114#23 |
| hybrid | P005 | Can bank holidays come out of my holiday allowance? | GOV-101#1 | GOV-101#2; GOV-101#15; GOV-101#17 |
| hybrid | P038 | I only started this morning. When can I first ask to change the days I work? | GOV-105#13 | GOV-105#1; GOV-101#7; GOV-105#17 |
| hybrid | P039 | I've changed my mind about the hours I asked for. How should I tell my boss t... | GOV-105#15 | GOV-110#3; GOV-105#18; GOV-103#9 |
| hybrid | P040 | Can my boss turn down my new hours without speaking to me first? | GOV-105#18 | GOV-109#19; GOV-104#13; GOV-109#16 |
| hybrid | P051 | How soon after starting a new job can I qualify for Paternity Leave? | GOV-107#11 | GOV-107#16; GOV-107#3; GOV-107#17 |
| hybrid | P053 | We're having twins. Do I get twice as much time off as their dad? | GOV-107#3 | GOV-106#2; GOV-106#8; GOV-107#2 |
| hybrid | P056 | I've booked my paid week when the baby's due, but I need to move it. How much... | GOV-107#9 | GOV-107#16; GOV-107#3; GOV-107#3 |
| hybrid | P058 | How is Statutory Shared Parental Pay calculated each week? | GOV-108#11 | GOV-108#10; GOV-108#1; GOV-108#3 |
| hybrid | P078 | Can I just tell my manager I'm leaving or does it have to be on paper? | GOV-110#2 | GOV-106#11; GOV-101#20; GOV-113#29 |
| hybrid | P108 | I have to wear a plain shirt to work. Can I get tax back for washing it? | GOV-115#9 | GOV-115#10; GOV-115#1; GOV-115#7 |
| hybrid | P109 | Can I get tax back for driving to the same office where I always work? | GOV-115#14 | GOV-115#4; GOV-115#5; GOV-115#1 |
| hybrid | P112 | I've been here six months and want to quit. How much notice do I owe, and do ... | GOV-101#23, GOV-110#2 | GOV-101#21; GOV-101#10; GOV-101#18 |
| hybrid | P115 | I left work one day because Mum had an emergency, then got ill myself later t... | GOV-102#5, GOV-106#11 | GOV-106#11; GOV-106#7; GOV-106#2 |
| hybrid | P116 | I'm 17 and past school leaving age. Can work put me on a seven-hour shift wit... | GOV-103#1, GOV-104#10 | GOV-104#10; GOV-104#7; GOV-103#4 |
| hybrid | P118 | My lunch break is usually a meeting with clients. Does it count as work, and ... | GOV-103#6, GOV-104#6 | GOV-104#2; GOV-104#6; GOV-104#1 |
| hybrid | P120 | The childminder didn't show up today and I need to change my hours longer ter... | GOV-105#13, GOV-106#9 | GOV-105#17; GOV-103#9; GOV-105#13 |
| hybrid | P121 | I work from home now. Does that count as remote working, and can I get tax re... | GOV-105#5, GOV-115#3 | GOV-115#3; GOV-115#4; GOV-115#5 |
| hybrid | P122 | My partner went into labour early and relies on me to drive her in. What time... | GOV-106#8, GOV-107#3 | GOV-106#8; GOV-108#17; GOV-107#1 |
| hybrid | P123 | Can I use emergency leave for a scan we already have booked, or is there a di... | GOV-106#4, GOV-107#6 | GOV-106#8; GOV-107#16; GOV-107#13 |
| hybrid | P124 | We're both eligible for leave. How much time can I take as the dad, and how m... | GOV-107#3, GOV-108#10 | GOV-108#10; GOV-107#4; GOV-108#16 |
| hybrid | P125 | Can we start sharing leave before the baby's here, and how much warning does ... | GOV-107#9, GOV-108#12 | GOV-107#3; GOV-107#16; GOV-107#16 |
| hybrid | P126 | I just started a new job. If we both want shared leave, how does my length of... | GOV-107#11, GOV-108#4 | GOV-107#3; GOV-107#4; GOV-107#16 |
| hybrid | P128 | I've worked here eight years. How does the statutory minimum notice compare i... | GOV-109#13, GOV-110#2 | GOV-109#13; GOV-109#9; GOV-110#6 |
| hybrid | P130 | I'm being made redundant after three years and will stop paying into the work... | GOV-109#9, GOV-113#23 | GOV-109#9; GOV-109#9; GOV-109#1 |
| hybrid | P135 | I'm taking a week of statutory holiday. Will I get a week's pay and will the ... | GOV-113#24, GOV-101#10 | GOV-101#10; GOV-101#14; GOV-113#25 |
| hybrid | P136 | Does time off for jury duty pay the same as a week of statutory holiday? | GOV-114#9, GOV-101#10 | GOV-114#8; GOV-101#4; GOV-114#7 |
| hybrid | P137 | I've just started a job and have jury service coming up. Can I take that time... | GOV-114#8, GOV-105#13 | GOV-114#22; GOV-114#23; GOV-114#23 |
| hybrid | P138 | Do I need to show work paperwork for both a jury summons and the emergency le... | GOV-114#8, GOV-106#11 | GOV-114#18; GOV-114#10; GOV-114#14 |
| hybrid | P139 | I've got to travel to court for jury service, then to a temporary site for wo... | GOV-114#38, GOV-115#21 | GOV-114#15; GOV-114#19; GOV-114#11 |
| hybrid | P140 | I'm a 20-year-old new apprentice and work wants me to pay for safety gear. Wh... | GOV-112#2, GOV-115#11 | GOV-112#2; GOV-112#1; GOV-112#3 |
| hybrid | P186 | Emergency time off when my dad's care falls through has to be paid, doesn't it? | GOV-106#3 | GOV-106#9; GOV-106#7; GOV-106#8 |
| hybrid | P190 | The jury letter came last week. Can I leave it a month before I reply? | GOV-114#27 | GOV-114#22; GOV-114#23; GOV-114#23 |
| hybrid | P198 | I'm being made redundant. How long do I get to try the replacement job? Put s... | GOV-109#20 | GOV-109#23; GOV-109#16; GOV-109#9 |
