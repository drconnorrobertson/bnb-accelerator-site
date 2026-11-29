"""Property-neutral answers for the short-term rental buyer question library."""

import re
import unicodedata
from pathlib import Path


SITE = "https://www.bnbaccelerator.com"
SOURCE = {
    "buy": ("/buy-a-short-term-rental/", "Short-term rental purchase guide"),
    "budget": ("/tools/first-str-purchase-budget/", "First purchase budget calculator"),
    "markets": ("/guides/str-market-analysis-report/", "Market analysis guide"),
    "returns": ("/str-cash-flow-analysis/", "Short-term rental cash flow analysis"),
    "downside": ("/tools/str-downside-calculator/", "Downside calculator"),
    "revenue": ("/tools/str-revenue-calculator/", "Short-term rental revenue calculator"),
    "reserve": ("/tools/rental-replacement-reserve/", "Replacement reserve calculator"),
    "breakeven": ("/underwriting/break-even-occupancy/", "Break-even occupancy guide"),
    "cap": ("/answers/what-is-a-good-cap-rate-for-airbnb/", "Airbnb cap rate guide"),
    "turnkey": ("/guides/bnb-turnkey-management-handoff/", "Turnkey management handoff"),
    "manager": ("/guides/str-property-management-sop/", "Property management operating checklist"),
    "handoff": ("/field-guides/purchase-to-launch-responsibility-matrix/", "Purchase-to-launch responsibilities"),
    "match": ("/guides/str-search-property-match-questions/", "Property search criteria guide"),
    "agent": ("/field-guides/buyers-agent-vs-real-estate-attorney/", "Buyer’s agent and attorney roles"),
    "file": ("/resources/str-acquisition-evidence-room/", "Acquisition evidence checklist"),
    "data": ("/underwriting/seller-financials/", "Seller financials guide"),
    "financing": ("/financing/conventional-vs-dscr/", "Conventional and DSCR financing comparison"),
    "downpayment": ("/financing/down-payment-strategies/", "Down payment guide"),
    "closing": ("/financing/closing-costs-and-reserves/", "Closing costs and reserves guide"),
    "dscr": ("/financing/dscr-loans/", "DSCR loan underwriting guide"),
    "appraisal": ("/field-guides/appraisal-vs-rental-revenue-analysis/", "Appraisal and rental revenue evidence"),
    "entitlement": ("/regulations/", "Short-term rental regulation starting points"),
    "hoa": ("/underwriting/hoa-restrictions/", "Association restrictions guide"),
    "permit": ("/underwriting/permit-transfer/", "Permit transfer checklist"),
    "title": ("/field-guides/title-commitment-vs-land-survey/", "Title and survey verification"),
    "insurance": ("/field-guides/insurance-quote-vs-binder-policy/", "Insurance quote, binder and policy checklist"),
    "flood": ("https://www.floodsmart.gov/get-insured/eligibility", "FEMA flood insurance eligibility"),
    "floodmap": ("/field-guides/fema-map-letter-purchase-file/", "FEMA flood map verification"),
    "p527": ("https://www.irs.gov/publications/p527", "IRS Publication 527, Residential Rental Property"),
    "p925": ("https://www.irs.gov/publications/p925", "IRS Publication 925, Passive Activity and At-Risk Rules"),
    "tax": ("/guides/str-tax-savings-checklist/", "Short-term rental tax preparation checklist"),
    "material": ("/tax-strategy/material-participation/", "Material participation records"),
    "costseg": ("/tax-strategy/cost-segregation/", "Cost segregation guide"),
    "furniture": ("/guides/str-furnishing-design-guide/", "Short-term rental furnishing guide"),
    "airfees": ("https://www.airbnb.com/help/article/1857", "Airbnb host service fees"),
    "airroles": ("https://www.airbnb.com/help/article/1536", "Airbnb host and listing roles"),
    "account": ("/field-guides/unlisting-future-reservations/", "Future reservation handoff checklist"),
    "contents": ("/field-guides/rental-insurance-contents-evidence/", "Furnishing and contents evidence"),
    "assumptions": ("/field-guides/acquisition-assumption-register/", "Acquisition assumption register"),
    "season": ("/guides/airbnb-recession-risk/", "Short-term rental demand risk guide"),
    "inspect": ("/field-guides/home-inspector-vs-structural-engineer/", "Property inspection scope"),
    "second": ("https://selling-guide.fanniemae.com/sel/b2-1.1-01/occupancy-types", "Fannie Mae occupancy types"),
    "short": ("/answers/what-is-a-short-term-rental/", "Short-term rental definition guide"),
    "basis": ("https://www.irs.gov/publications/p551", "IRS Publication 551, Basis of Assets"),
    "exchange": ("https://www.irs.gov/instructions/i8824", "IRS Form 8824 instructions for like-kind exchanges"),
    "lodging": ("https://www.airbnb.com/help/article/318", "Airbnb collection and remittance of lodging taxes"),
    "transfer": ("https://www.airbnb.com/help/article/1431", "Airbnb account ownership and reservation transfers"),
    "aircover": ("https://www.airbnb.com/help/article/279", "Airbnb Host Damage Protection"),
}


def _normalize(value):
    value = unicodedata.normalize("NFKD", value.casefold())
    value = re.sub(r"[’']", "", value)
    return " ".join(re.findall(r"[a-z0-9]+", value))


def _sources(keys, root):
    sources = []
    for key in dict.fromkeys(keys):
        url, label = SOURCE[key]
        if url.startswith("/"):
            if not (Path(root) / url.strip("/") / "index.html").is_file():
                raise ValueError(f"Missing buyer evidence route: {url}")
            url = SITE + url
        sources.append((url, label))
    return sources


def _answer(answer, checks, keys, root):
    return answer, checks.split(" | "), _sources(keys.split(), root)


def general_answer(question, topic, root):
    """Return an answer, checklist and sources, or None for an unhandled question."""
    recipe = ANSWERS.get(_normalize(question))
    if recipe:
        return _answer(*recipe, root)
    return _property_answer(question, root)


# One recipe can cover equivalent ways to ask the same buyer question.
ANSWERS = {}


def _register(questions, answer, checks, sources):
    for question in questions.split(" | "):
        normalized = _normalize(question)
        if normalized in ANSWERS:
            raise ValueError(f"Duplicate buyer answer: {question}")
        ANSWERS[normalized] = answer, checks, sources


_register(
    "Is buying a short-term rental a good investment? | Is owning an Airbnb property worth it? | is owning an airbnb worth it | is buying an airbnb worth it | is airbnb a good investment | is a vacation rental a good investment | is buying a vacation home worth it | are vacation homes good investments",
    "It can be if the address can legally operate, the property makes enough after realistic expenses and debt, and you can carry it through a weak season. Compare the downside case and a permitted alternative use with the cash invested before deciding what to offer.",
    "Confirm address-level eligibility and insurance | Model annual owner cash flow and total cash required | Price a permitted fallback",
    "buy downside",
)
_register(
    "Is Airbnb still worth it in 2026? | Are Airbnbs still profitable in 2026? | are airbnbs profitable | is airbnb still profitable | is airbnb still worth it | are short term rentals profitable | is owning an airbnb profitable | are vacation rentals profitable",
    "Individual Airbnb properties can still make money. To judge a current purchase, use recent comparable stays, the price you will actually pay, current lending and insurance quotes, and an off-season scenario. A seller’s past profit can disappear at a new purchase price or debt payment.",
    "Compare recent monthly booked nights and rates | Rerun the model at the new loan payment and insurance premium | Stress-test a slower first season",
    "returns downside",
)
_register(
    "What is the downside of owning an Airbnb? | How risky is owning an Airbnb? | What is the biggest risk of owning a rental property?",
    "A short-term rental has variable revenue against fixed costs. Underwrite delayed licensing, weaker rates, repairs, and loss of insurability as separate risks, then see how many months your reserves can carry them. The biggest risk depends on which assumption the deal cannot survive.",
    "Identify the assumption that makes the deal fail first | Price the cost of an operating interruption | Confirm a backup use the rules allow",
    "downside assumptions",
)
_register(
    "How much do Airbnb owners actually make? | how much can you make on airbnb | how much do airbnb owners make | how much money can you make on airbnb",
    "Estimate property-level earnings from occupied nights and the rates they actually book at. Subtract platform charges, operating costs, and the loan payment to calculate owner cash flow, then set aside reserves for replacement and surprises. A host’s gross payout does not tell you their take-home amount.",
    "Use a month-by-month rate and occupancy forecast | Reconcile payout and revenue definitions | Include debt service and replacement reserves",
    "revenue returns",
)
_register(
    "Is the short-term rental market crashing?",
    "A national headline cannot answer whether the market you intend to buy in is weakening. Compare year-over-year occupancy, nightly rates, revenue per available night, and active comparable listings for the same months. If listings are rising while revenue per available night falls, retest the purchase at the lower numbers.",
    "Use the same season, property type and search radius | Check listing growth and booked nights together | Retest the buy price with current revenue",
    "markets season",
)
_register(
    "What is the 1% rule for rental property?",
    "The 1% rule is a shorthand screen in which monthly gross rent equals 1% of the purchase price, such as $2,500 on a $250,000 property. For weekly or nightly rentals, use an annualized estimate and check how monthly seasonality, expenses and debt affect the result.",
    "Write down which price and revenue you used | Calculate actual operating costs and debt service",
    "returns",
)
_register(
    "What is the 2% rule for rental property?",
    "The 2% rule screens for monthly gross rent of 2% of the purchase price, such as $4,000 on a $200,000 property. Short-term rental revenue can occasionally look high by this screen while turnovers, furnishing and insurance erase the margin.",
    "Convert a full year of projected bookings to a monthly average | Inspect how much remains after expenses, debt and reserves",
    "returns revenue",
)
_register(
    "What is the 7% rule for rental property?",
    "There is no single standardized 7% rental property rule. If someone uses it in a deal pitch, ask whether the percentage means gross yield, cap rate, or cash-on-cash return. Those measures treat operating costs and financing differently, even when they happen to show the same number.",
    "Ask for the numerator and denominator | Recalculate the measure using the written deal assumptions",
    "cap returns",
)
_register(
    "What is the 50% rule in rental property?",
    "The 50% rule is a rough screen that assumes operating expenses consume half of gross rent before debt service. Replace the rule with property-level numbers for insurance, cleaning, utilities, management, repairs and taxes. Separately show debt, reserve funding and major capital work.",
    "Identify costs included in the expense estimate | Compare it with actual seller statements and current quotes",
    "returns data",
)
_register(
    "Can you Airbnb your primary residence? | can i airbnb my primary residence",
    "Possibly. Check the rules for hosted room rentals and whole-home rentals separately. Confirm registration, how your jurisdiction proves primary residence, any annual caps, and whether your mortgage, lease, insurer or association permits the activity.",
    "Find the city or county’s address-specific rule | Determine how the lender or insurer treats the intended use | Check association and lease restrictions if applicable",
    "entitlement hoa",
)
_register(
    "Do I need an LLC to run an Airbnb? | do i need an llc for airbnb | Should I put my rental house in an LLC? | Should I buy a short-term rental in my name or through an LLC? | how to buy an airbnb with an llc",
    "An LLC is one ownership option. Decide before the offer which person or entity can close under the loan, accept the permit, and be named on the insurance policy. Ask counsel and your tax adviser to evaluate personal guarantees, ownership costs, liability exposure, and the consequences of a later transfer.",
    "Confirm the lender permits the entity on title | Match the insured, applicant and closing entity | Compare filing costs and professional advice before taking title",
    "financing insurance tax",
)
_register(
    "What is the tax loophole for Airbnb? | What is the tax loophole for short-term rentals? | what is the short term rental tax loophole",
    "The phrase usually refers to the passive-activity rules for short guest stays. An average customer-use period of seven days or less can move an activity outside the passive-rule definition of rental activity. Treatment of losses then depends on material participation and other limits. Calculate the purchase without assuming a tax benefit until an adviser reviews your facts.",
    "Compute average customer use from booking records | Document who does what work and when | Review loss limitations and any personal use with a tax adviser",
    "p925 material p527",
)
_register(
    "Do I pay tax on my Airbnb income? | Do I have to report my Airbnb income on taxes? | How much tax will I pay on my Airbnb?",
    "Airbnb receipts generally belong in the income calculation, subject to special rules for limited rental of a home. Reconcile gross rental receipts, refunds, expenses, personal use and tax payments before estimating what you owe. Income tax and lodging tax are separate, and a platform may collect only some lodging taxes.",
    "Reconcile booking records to deposits and tax forms | Track personal-use and rented nights | Confirm federal, state and local reporting with an adviser",
    "p527 tax",
)
_register(
    "What is the 14 day rental rule called?",
    "It is commonly called the Augusta Rule, or the federal 14-day home rental rule. IRS guidance explains that if you use the dwelling as a home and rent it fewer than 15 days during the year, the rental income generally is excluded and rental expenses are not deducted. Keep records of both types of use.",
    "Count rented days across all channels | Verify personal-use treatment with a tax adviser | Keep records showing dates and use",
    "p527",
)
_register(
    "What is the most tax-efficient way to own rental property?",
    "Start with the intended use, owners, financing and expected holding period. Entity choice, depreciation, use of losses and a later sale can each change the comparison. Ask your tax adviser for a side-by-side model of ownership alternatives with purchase, annual and exit costs.",
    "Document investor names and expected personal use | Compare federal and state costs across ownership options | Include sale and transfer assumptions",
    "tax p527",
)
_register(
    "Are there any tax benefits to owning a rental property? | Can I write off an Airbnb as a business expense? | What expenses can I claim for my Airbnb? | can i write off airbnb expenses",
    "Qualifying rental expenses can include ordinary operating costs and depreciation. The purchase price and improvements generally follow basis and depreciation rules, while personal use and passive-activity rules can limit deductions. Classify each expense using invoices before estimating a tax benefit.",
    "Separate operating expenses, improvements and furnishings | Track personal use and when assets enter service | Review deductions and losses with a tax adviser",
    "p527 p925",
)
_register(
    "Can you write off a mortgage for Airbnb?",
    "The rental share of qualifying mortgage interest may be deductible. Mortgage principal is tracked as financing and affects cash flow. Keep the lender’s annual statement and allocate interest between rental and personal use when required.",
    "Break the loan payment into principal, interest and escrow | Reconcile interest with the annual lender statement | Record rental and personal days",
    "p527",
)
_register(
    "Can I get a loan for my Airbnb property? | Can you finance Airbnb rentals? | What type of mortgage can I use to buy a short-term rental? | how to finance an airbnb | how to finance a short term rental | how to finance an airbnb property",
    "There are loan programs for rental purchases, including investment-property and some DSCR products. Tell the lender whether you intend to live there, use it personally, or operate it as a full-time rental. Compare lender treatment of the address, rental income and property type before relying on a quote.",
    "Request written eligibility for intended use and property type | Compare rate, points, down payment, reserves and any prepayment terms",
    "financing dscr",
)
_register(
    "How much money do I need to buy an Airbnb property? | How much does it cost to buy and set up an Airbnb? | How do I know if I can afford a short-term rental? | how much does it cost to start an airbnb | how much does it cost to buy an airbnb",
    "Budget down payment and closing costs, then add furnishing, repairs, applications, setup, carrying costs before launch and post-closing reserves. The workable price is the one that leaves enough cash after closing to absorb a slower start or repair.",
    "Get cash-to-close, setup and insurance estimates | Reserve funds for licensing delays and unplanned work | Set a maximum offer using total cash required",
    "budget closing",
)
_register(
    "Do I have to tell my mortgage lender if I do Airbnb?",
    "Disclose your intended rental use when applying and ask how the loan documents classify it. If you already own the property, have the lender or servicer clarify the occupancy provisions in writing before advertising it. Also confirm terms with your insurer.",
    "Read occupancy representations and restrictions | Obtain written lender or servicer guidance | Confirm insurance for the same use",
    "second financing insurance",
)
_register(
    "Is running an Airbnb hard? | Is buying an Airbnb more work than owning a long-term rental?",
    "Short stays create repeated pricing, messaging, cleaning and inspection work. Compare the hours you can cover with what a manager or co-host will do. Decide who handles same-day turnovers, late-night calls, cancellations and spending approvals before assuming it can run remotely.",
    "Map the work for one booking and for a guest emergency | Price manager scope and backup provider coverage | Set a budget authority and escalation owner",
    "manager handoff",
)
_register(
    "What insurance do I need for my Airbnb? | Can I get short-term rental insurance before closing? | Does homeowners insurance cover Airbnb use? | does homeowners insurance cover airbnb | how much does airbnb insurance cost",
    "Ask a broker to quote coverage that explicitly accommodates the rental use and property features. Compare building, contents, guest liability and potential income interruption, including deductibles and exclusions. Have the lender confirm acceptable coverage and secure a binder with the right effective date before closing.",
    "Disclose the booking channels and guest amenities | Compare short-term rental wording and limits | Get insurer and lender confirmation before closing",
    "insurance contents",
)
_register(
    "How do I buy my first short-term rental? | how to buy a short term rental property | how to buy an airbnb property | how do i buy an airbnb property | how to buy an airbnb investment property | how to buy a vacation rental property | how to invest in airbnb | how to invest in short term rentals | how to invest in vacation rentals",
    "Set a cash budget and financing plan, narrow the markets, and confirm which addresses can operate. Underwrite comparable bookings and costs, then protect the offer with appropriate review time for permits, financing, inspections and insurance. Plan the handoff before closing.",
    "Set cash and minimum return thresholds | Validate legal use, numbers and condition before the deadline | Assign launch tasks and funding",
    "buy file budget",
)
_register(
    "What are the best places to buy a short-term rental? | where to buy airbnb property | where is the best place to buy an airbnb | where to buy an airbnb | where to buy a vacation rental | where to invest in airbnb",
    "Shortlist markets with verifiable demand, reachable services, a viable permit path and purchase prices that leave cash after expenses and debt. Compare the same month, guest capacity and property class across markets. Apply the market screen to individual addresses before making an offer.",
    "Compare bedroom count, seasonality and revenue per available night | Estimate costs and identify relevant jurisdictions | Test at least one address-level alternative",
    "markets match",
)
_register(
    "Is it better to buy a short-term or long-term rental? | is airbnb more profitable than renting | is airbnb better than long term rental",
    "Run both uses on the same purchase price, using separate rent, vacancy, expense, labor and capital assumptions. Nightly rentals may collect more gross rent while adding furniture, utilities, turnovers and interruptions. Compare cash flow in both a typical year and a weak year.",
    "Compare achievable lease rent with annual nightly revenue | Budget management, utilities, turnover and wear separately | Confirm both uses are allowed",
    "returns downside",
)
_register(
    "Is it better to buy a vacation home or an investment property for Airbnb? | Can I buy an Airbnb and use it as a vacation home?",
    "Personal stays can make the home useful to you while reducing nights available to guests and changing how a lender, municipality and tax adviser classify it. Model the nights you actually want to use before choosing loan occupancy or estimating returns.",
    "Block personal dates in the projection | Ask for the loan and local rental rules in writing | Track personal use for tax planning",
    "second p527 revenue",
)
_register(
    "Should I buy a turnkey Airbnb or start from scratch?",
    "Compare the premium for a turnkey property with the cost and delay of furnishing a similar vacant property. Value transferable furniture and operating records separately from permits, listings, reviews and reservations that may need new arrangements.",
    "Request an included-items inventory and trustable revenue records | Confirm which operating assets can transfer | Budget a fresh launch if needed",
    "turnkey data permit",
)
_register(
    "How do I buy an Airbnb out of state? | how to manage an airbnb out of state",
    "Build a local team before you bid. Use local inspection, management and insurance professionals to verify property conditions and operating costs. Test how a guest issue reaches the person authorized to solve it while you are away.",
    "Verify address and association restrictions during diligence | Obtain local service schedules and on-call coverage in writing | Assign pre-closing, handoff and launch responsibilities",
    "agent handoff manager",
)
_register(
    "Should I buy a short-term rental with a business partner?",
    "A partner can share capital and responsibilities. Write down who contributes cash or work, who signs debt and guarantees, how distributions and cash calls work, and how either person can exit. Have counsel review the agreement before money is committed.",
    "Agree on debt guarantees, duties and voting rules | Set a process for reserves, cash calls and buyouts | Review how title, insurance and tax reporting will work",
    "handoff tax",
)
_register(
    "What should a first-time Airbnb investor avoid?",
    "Avoid pricing an offer from peak rates or a seller’s gross revenue alone. The avoidable mistakes are assuming a permit or listing transfers, omitting repairs and launch cash, and treating projected cash flow as certain before you check the evidence.",
    "Verify permit and address rules in writing | Reconcile revenue and price real costs | Set limits for purchase price and cash required",
    "file permit downside",
)
_register(
    "How long does it take to break even on an Airbnb?",
    "First distinguish operating break-even from recovering the purchase and setup cash. For payback, add monthly cash flow after debt and reserves until it equals your initial outlay. For operating break-even, compare expected occupied nights with the nights needed to cover ongoing costs.",
    "Compute operating and cash-flow break-even separately | Include startup months and seasonal losses | Report payback as a range",
    "breakeven budget",
)
_register(
    "Should I buy a cheap Airbnb or pay more for a better location?",
    "Price each address against conservative comparable revenue and the cost to operate it. Paying more can make sense only if the location supports enough incremental cash flow, lower risk, or a better fallback to justify the higher investment.",
    "Use nearby comps with comparable guest capacity | Compare incremental revenue against increased debt and purchase costs | Check alternative use at both addresses",
    "markets downside",
)
_register(
    "Where can I find short-term rental properties for sale? | how to find properties for airbnb | Where can I find furnished short-term rentals for sale?",
    "Start with a local agent’s listing search, vacation-rental listing filters and referrals from local managers. Search separately for currently operating rentals and homes with potential. Add a furniture schedule and legal eligibility as separate diligence items even when a listing advertises turnkey.",
    "Ask for a search by jurisdiction, budget and property type | Separate active rental, furnished sale and potential conversion | Confirm resale listing claims against source documents",
    "match agent file",
)
_register(
    "How do I find an Airbnb for sale with income history? | How can I tell if a listing is already operating as an Airbnb?",
    "Ask agents to identify properties with listing records and a seller willing to release monthly performance. Confirm with the listing URL, booking export and payout statements. Match the rental’s address and unit to the home being sold.",
    "Request a redacted calendar and at least one completed season | Match reservations and payouts to the correct property | Verify permits independently",
    "data file",
)
_register(
    "How do I find a real estate agent who specializes in short-term rentals?",
    "Interview local buyer agents who can point to relevant purchases, explain address-level permit diligence and tell you who verifies the restrictions. Ask how they help validate seller income and what falls to counsel, a lender or inspector.",
    "Ask for relevant deals and jurisdiction experience | Request a sample diligence checklist and compensation terms",
    "agent match",
)
_register(
    "Where do investors find off-market vacation rentals for sale? | Can I buy a short-term rental directly from its owner?",
    "Local brokers, managers and owner networks can surface properties before public listing. A direct sale still needs title review, inspection, financing, eligibility verification, and a contract that specifies which business assets or bookings are involved.",
    "Compare terms and condition with public alternatives | Put the asset schedule and diligence deadlines in the contract | Use an independent closing process",
    "agent title file",
)
_register(
    "How do I compare vacation rental listings across markets?",
    "Create a common underwriting template with the same definitions of booked nights, rent, fees, operating expenses, debt and startup costs. Benchmark each property against its own localized comps. Compare the resulting owner cash flow on the same timeline.",
    "Align property class and seasonal comparison period | Use local expenses and legal assumptions | Check both expected and downside results",
    "markets returns",
)
_register(
    "How do I find a vacation rental close enough to manage myself?",
    "Choose a drive-time boundary based on how quickly you can take over a failed turnover or maintenance call. Map primary and backup cleaners, contractors and site access in the same area before committing to self-management.",
    "Test weekday and weekend travel times | Confirm backup local service and emergency access | Compare self-management hours to a manager’s quote",
    "manager match",
)

_register(
    "How much down payment do I need for a short-term rental? | how much down payment for investment property | how much down payment for a vacation home",
    "Down payment depends on loan program, occupancy, property type and your application. A smaller down payment increases the loan balance and may change pricing or reserve requirements. Compare written quotes with the same intended use and purchase price.",
    "Ask for minimum down payment and total cash to close | Compare pricing and post-close reserves | Run cash flow at the actual payment",
    "downpayment financing",
)
_register(
    "how to buy an airbnb with no money down | how to buy a vacation rental with no money down | how to buy an airbnb with no money",
    "Treat a no-money-down pitch as a financing proposal that needs verification. Partner equity, seller financing, or borrowing against another home can reduce what you bring to closing while increasing debt or giving someone else an ownership interest. You still need a credible plan for closing costs, setup and reserves.",
    "Confirm the lender accepts the source of funds | Compare payments, balloon obligations and guarantee exposure | Identify who funds launch and losses",
    "downpayment closing",
)
_register(
    "Can I qualify for a DSCR loan using projected Airbnb income? | Can I close a DSCR loan before the property has an active Airbnb listing?",
    "Some DSCR loan programs will consider rental projections on an unlisted purchase. Ask which projection or appraisal inputs the exact program accepts, and whether it requires a permit or adds a discount to nightly income. Use a separate conservative revenue model to make your bid.",
    "Request the program’s income-evidence requirements | Ask when license verification is needed | Retest the loan with discounted projected revenue",
    "dscr appraisal",
)
_register(
    "Do lenders use gross or net Airbnb revenue for a DSCR loan?",
    "The lender’s formula controls. Ask what rental income goes in the numerator after any discounts or expense allowances, and which payment components go in the denominator. Keep the lender calculation separate from property cash flow, which has additional costs.",
    "Get the lender’s actual DSCR worksheet | Confirm how it treats cleaning revenue, taxes, insurance and dues | Calculate owner cash flow separately",
    "dscr returns",
)
_register(
    "What DSCR ratio do short-term rental lenders require?",
    "There is no single requirement across lenders. Ask for the minimum ratio for that property, loan size and leverage, and have the lender show how it defines income and covered payments. Test the actual pay rate and an income haircut.",
    "Request minimum DSCR and pricing tiers | Verify whether rates, taxes, insurance and dues use current figures | Model a downside independently",
    "dscr downside",
)
_register(
    "Can I buy an Airbnb with a second-home mortgage?",
    "Only if your actual use and lending program fit the lender’s second-home terms. For example, Fannie Mae’s eligibility weighs occupancy, exclusive control, management arrangements and whether rental income is used to qualify. Disclose your plans when applying.",
    "Request the lender’s occupancy rules | Disclose expected rentals and any manager agreements | Compare an investment-property quote",
    "second financing",
)
_register(
    "Can I use FHA financing if I live in part of the property and rent out the rest?",
    "Ask an FHA lender whether your specific property and intended use qualify. Living in one unit alone does not establish that transient rentals in the rest qualify. Identify legal unit count and whether the planned rental is nightly or a residential lease before relying on the program.",
    "Send your intended use and unit layout to the lender | Confirm address-level rules for each unit | Compare qualification using lawful long-term rents",
    "financing entitlement",
)
_register(
    "Can I use a HELOC to buy a short-term rental? | Can I buy an Airbnb using equity from a rental I already own? | how to use a heloc to buy a rental property",
    "A lender may let you use available equity if the borrower, existing property and new loan qualify. Compare a line of credit, home equity loan and refinance by total payments, rate changes and which property secures the debt. Ask the purchase lender how it treats borrowed funds.",
    "Check supported equity, draw and repayment terms | Include both properties’ debt and reserves | Model variable rates and vacancy together",
    "downpayment downside",
)
_register(
    "Can I finance Airbnb furniture and renovations?",
    "Possibly through a renovation loan, separate borrowing or negotiated seller terms. Confirm which costs count toward appraised collateral and when a lender will release proceeds. Put the furniture purchases and contractor draw schedule in your cash forecast.",
    "Separate included inventory, future furnishing and improvements | Confirm allowed uses, bid and draw requirements | Price payment and carrying costs during work",
    "financing furniture budget",
)
_register(
    "Can I use seller financing to buy an existing Airbnb?",
    "A willing seller can propose financing, subject to the transaction, existing liens and applicable law. Ask a real estate attorney to review the terms, lender restrictions, payment schedule, security, balloon and default consequences before you agree.",
    "Verify title and existing mortgage provisions | Model payments and the cost of refinancing a balloon | Document what transfers at closing",
    "title closing",
)
_register(
    "Can I buy a vacation rental through an LLC with a conventional mortgage?",
    "Ask the lender whether the specific conventional program allows the LLC as borrower and on title. Borrower eligibility, entity vesting and a post-close transfer are distinct questions. Disclose the intended ownership and compare a program designed to lend to entities if needed.",
    "Get written borrower and vesting guidance | Ask about a transfer after closing before assuming it is allowed | Match the insurance and permit applicant to approved title",
    "financing insurance",
)
_register(
    "Do I need landlord experience to qualify for an Airbnb loan?",
    "Experience is program-specific. Ask whether it changes your eligibility, required reserves, leverage or the share of projected income the lender will accept. A written management agreement may matter under some programs.",
    "Disclose your operating and ownership history | Ask what proof of management or income is accepted | Compare terms as a first-time operator",
    "financing dscr",
)
_register(
    "What credit score do I need for a short-term rental loan?",
    "Lenders set score, leverage and pricing requirements for each program. Ask which credit score they use and what changes at the next pricing tier. Compare the resulting monthly payments on the same occupancy classification and property.",
    "Request an indicative quote for your borrowing profile | Confirm what drives pricing and rate locks | Include reserve requirements",
    "financing closing",
)
_register(
    "How much cash do lenders require in reserve for an Airbnb mortgage?",
    "Ask the lender to state its post-close reserve requirement in months of the defined housing payment, which accounts qualify, and whether other financed properties add reserves. Build a separate operating reserve for downtime, repairs and launch.",
    "Confirm acceptable accounts and reserve calculation | Keep lender reserves, closing cash and operating liquidity visible separately",
    "closing reserve",
)
_register(
    "Can I get a mortgage on an Airbnb with unpermitted bedrooms?",
    "Ask the jurisdiction and lender to confirm how the additional rooms are treated. An appraisal or permit may exclude them, and unresolved work can affect lending, insurance and legal guest capacity. Underwrite only the permitted configuration until there is a documented path to resolve the issue.",
    "Compare listing layout with approved plans and permit records | Have the lender and insurer review discrepancies | Model revenue at verified legal capacity",
    "appraisal entitlement inspect",
)
_register(
    "What documents do lenders accept as proof of vacation rental income?",
    "Ask for the lender’s checklist before making an offer. It may request platform history, operating statements, tax returns, a rent schedule or appraisal, or another approved projection depending on the loan. Confirm which period and units it must cover.",
    "Request original, redacted documents from the seller | Confirm if trailing actuals or projected income are accepted | Match the income evidence to the subject address",
    "dscr data appraisal",
)
_register(
    "What happens if an Airbnb appraisal comes in below my offer?",
    "A lower appraisal can reduce the amount the lender will advance. Check the contract deadlines and appraisal or financing contingencies. Depending on the agreement, options can include renegotiating, putting down more cash, challenging a supported error or terminating.",
    "Ask the lender for the revised loan and cash requirement | Discuss deadlines and rights with the transaction team | Recalculate returns at any revised terms",
    "appraisal closing",
)
_register(
    "Can I qualify for a short-term rental mortgage if I am self-employed?",
    "Possibly. Compare a program that verifies your qualifying income with a program that underwrites rental cash flow. Ask what documentation each requires and model the effects of different rates, closing costs, reserves and prepayment terms.",
    "Disclose business income and ownership to the lender | Request documentation requirements for each loan | Compare written terms on the same address",
    "financing dscr",
)
_register(
    "How do I calculate cash-on-cash return for a short-term rental? | what is a good roi for airbnb",
    "Divide annual pre-tax owner cash flow after operating costs and debt by the actual cash you invest, including down payment, closing and launch cash. For example, $8,000 of annual owner cash flow on $100,000 invested is 8%. State how you treat replacement reserves.",
    "Use the same reserve and cash-investment definitions across deals | Compare the number under base and downside assumptions | Set a target based on your risk and alternatives",
    "returns downside",
)
_register(
    "How do I calculate break-even occupancy for an Airbnb?",
    "Divide annual fixed costs by contribution per booked night to get required occupied nights, then divide by marketable nights. Contribution per night is net nightly revenue less per-night costs and a share of per-stay costs. Include debt and reserves if calculating an owner cash break-even.",
    "Exclude closed and personal-use dates from marketable nights | Estimate cleaning cost per booked night using typical stay length | Compare required nights with off-season demand",
    "breakeven revenue",
)
_register(
    "What is a good cap rate for a vacation rental? | what is a good cap rate for short term rentals",
    "Cap rate equals stabilized net operating income divided by purchase price or value. A suitable rate depends on comparable sales and the risk of the income. Calculate it on consistent operating costs and show debt separately when assessing what you would personally earn.",
    "Use stabilized annual net operating income and a stated price | Compare similar properties in the same market | Recheck with realistic management and maintenance",
    "cap returns",
)
_register(
    "How much should I set aside for maintenance on a vacation rental?",
    "Build a property-specific plan for routine repairs and major replacements. List the age, condition, replacement cost and expected remaining life of HVAC, roof, appliances and amenities. Keep immediate inspection findings separate so you do not amortize work that is due now.",
    "Collect service records and contractor quotes | Fund planned replacements each month | Retain a separate reserve for surprises",
    "reserve inspect",
)
_register(
    "How do I estimate Airbnb revenue before making an offer? | how to estimate airbnb income",
    "Compare similar legal listings in the same submarket and use monthly booked nights and achieved nightly rates. Adjust for guest capacity, amenities, access and the months you can actually operate. Reconcile the result with seller statements if there is an operating history.",
    "Choose nearby comps with similar guest capacity and property features | Build monthly occupancy and rate inputs | Reconcile seller claims to payout records",
    "revenue data markets",
)
_register(
    "How do I build a conservative short-term rental pro forma?",
    "Start with rent by month and property-level costs. Use verifiable comps and signed quotes, add startup downtime, and build a downside case with weaker rates, delayed licensing and unexpected repairs. Record the source and confidence for each input.",
    "Mark each input as verified, estimated or unresolved | Include debt and startup costs in owner cash flow | Identify the lowest reserve balance in the downside case",
    "assumptions downside budget",
)
_register(
    "What expenses should I include in an Airbnb profit calculator? | how much does it cost to run an airbnb | how to calculate airbnb profit",
    "Include management, cleaning and laundry, supplies, utilities, insurance, tax, dues, maintenance and platform costs. Show financing and capital reserves below the operating result. Expense treatment should match whether projected revenue is gross or net of fees.",
    "List fixed, per-night and per-stay costs separately | Check for fees already netted from revenue | Include known repair and replacement costs separately",
    "returns revenue reserve",
)
_register(
    "How do I estimate cleaning costs for a short-term rental?",
    "Estimate turns from booked nights and typical stay length. Multiply turnovers by a local quote covering laundry and supplies, then add deep-clean and rush-turn provisions. Compare it with cleaning fees collected from guests to find the owner’s actual exposure.",
    "Get quotes from primary and backup cleaners | Estimate turns and deep cleans by month | Reconcile gross cleaning fees versus net cost",
    "manager returns",
)
_register(
    "How do I tell if an Airbnb seller’s revenue includes cleaning fees?",
    "Request the platform transaction export and find separate lines for nightly charges, guest cleaning fees, host service fees, refunds and taxes. Rebuild several monthly totals and compare them with the seller’s revenue figure and bank deposits.",
    "Reconcile gross booking amounts to payout | Verify how cleaning revenue and cleaner invoices were recorded | Label each revenue metric in the underwriting file",
    "data airfees",
)
_register(
    "How do I compare Airbnb revenue estimates from different tools?",
    "Align the address, date range, comp type, legal capacity, fees and available-night definition across tools. Ask whether blocked dates are recognized as bookings and whether the outputs show gross booking charges or host payouts. Use the range to stress-test the purchase.",
    "Record assumptions and comp set for each estimate | Compare monthly values with actual statements where available | Underwrite a conservative value if material differences remain",
    "assumptions revenue data",
)
_register(
    "How do I underwrite an Airbnb that was only open for part of the year?",
    "Use actuals for months with verified stays. Estimate the missing months from comparable listings in the same seasons. Establish why the property was closed and whether the reason can recur. Avoid multiplying a few peak months into a full-year forecast.",
    "Obtain actual open dates and reason for closures | Select calendar-month comparable data | Carry closure risk into the downside case",
    "data season downside",
)
_register(
    "How do I estimate nightly rates for a rental with few comparable listings?",
    "Expand the radius or alter one property attribute at a time so you can tell which differences affect price. Compare booked performance if available. Use ranges for weakly supported adjustments and check whether the deal works without a premium.",
    "Log why each comp was included | Distinguish displayed rates from achieved rates | Model a lower rate if the unusual features have little supporting data",
    "markets assumptions revenue",
)
_register(
    "How do I estimate profit if I only rent my vacation home part time?",
    "Block personal dates first, including prime weekends, then apply rates and occupancy to the actual dates you intend to offer. Keep fixed ownership costs in the model and show the effect of both operating and personal use.",
    "Build a calendar with personal, rentable and maintenance nights | Calculate seasonal revenue on available dates | Discuss expense allocation with your tax adviser",
    "revenue p527",
)
_register(
    "Do Airbnb income projections include platform fees? | what does airbnb charge hosts",
    "It depends on the report and fee structure. Separate gross lodging charges, host service fees and fees the guest pays. Check the current fee terms for your setup and compare a sample reservation with its payout before modeling.",
    "Confirm which fee model applies to your listing | Compare booking subtotal and owner payout | Avoid subtracting a fee twice",
    "airfees data",
)
_register(
    "How do I stress-test a vacation rental deal for lower occupancy?",
    "Reduce booked nights by month and see which expenses actually fall with them. Keep mortgage payments, taxes and other fixed bills in the model. Test lower nightly rates and an interruption separately, then see how long the cash reserve lasts if they overlap.",
    "Specify whether reductions are percentage points or percentages | Check the worst monthly balance | Identify the price or financing terms that make the downside manageable",
    "downside breakeven",
)
_register(
    "How do I account for special assessments in a vacation rental pro forma?",
    "List announced assessments by amount, due date and who pays under the sale contract. Build timing into the cash forecast. Use association budgets, reserve studies and minutes to add a contingency for capital work that has been discussed but not approved.",
    "Request association financials, minutes and assessment notices | Negotiate responsibility for known amounts in writing | Stress-test the effect of future work or amenity shutdowns",
    "hoa reserve closing",
)
_register(
    "How do I estimate how long a new Airbnb will take to build reviews?",
    "Forecast bookings by month first. Estimate review accumulation using observed patterns from comparable new listings when available. For underwriting, leave room for a slower launch and evaluate how occupancy or rates could change without an established review history.",
    "Check when similar listings began receiving reviews | Use a launch ramp that respects eligible booking dates | Compare revenue with neither immediate reviews nor transfer",
    "revenue assumptions",
)
_register(
    "How do I compare gross yield and net yield for a vacation rental?",
    "Gross yield divides annual gross rental revenue by purchase price. Net yield deducts the operating costs you specify before using the same price denominator. State how you treat reserves, debt and closing costs because yield labels can differ between reports.",
    "Define the income and cost lines used by both measures | Reconcile operating profit to owner cash flow | Check seasonal expenses and realistic vacancy",
    "returns cap",
)
_register(
    "How much should I budget for a short-term rental property manager? | how much do airbnb property managers charge",
    "Ask for the full annual owner cost. Identify the percentage, revenue base, and whether cleaning, maintenance markups, onboarding or software are billed separately. Reprice quotes using the same sample year so the percentages are comparable.",
    "Ask which revenue generates management commission | Compare included services and additional fees | Review payout and cancellation terms",
    "manager returns",
)
_register(
    "How do I estimate utilities for a vacation rental with a pool or hot tub?",
    "Get a year of electric, gas and water bills and check whether the amenities were operating then. Separate weather effects and rate changes. Ask service providers to estimate heater, pump and refill use with your expected schedule.",
    "Request monthly bills and operating logs | Build seasonal energy and water estimates | Budget servicing and replacement separately",
    "reserve data",
)
_register(
    "how to calculate airbnb occupancy rate | what is a good occupancy rate for airbnb",
    "Divide booked nights by the nights available to rent over a stated period. Record owner stays, maintenance blocks and restrictions separately so comparisons use the same denominator. For a purchase, compare the observed rate with the occupancy required to cover costs.",
    "Calculate and label the denominator consistently | Compare the same month and market segment | Calculate address-level break-even occupancy",
    "breakeven markets",
)
_register(
    "How does personal use affect deductions on a vacation rental?",
    "Personal stays can require you to allocate expenses between rental and personal use. Whether the property is treated as used as a home can also affect loss limitations. Keep rental days, personal days, and days spent on repairs documented throughout the year.",
    "Reconcile reservations and owner-use dates across channels | Identify family stays and discounted stays for your adviser | Review allocation and deduction limits before filing",
    "p527",
)
_register(
    "Can I depreciate furnishings I buy with a turnkey Airbnb?",
    "Furniture used for the rental may be depreciable. Assign a supportable amount to purchased furnishings separately from buildings and land, keep the included-items list and record when those assets are ready and available for rental use.",
    "Keep a signed inventory and evidence supporting its value | Separate furniture from real property and personal items | Review placed-in-service date and asset classification",
    "p527 basis furniture",
)
_register(
    "Does cost segregation make sense when buying a short-term rental?",
    "A study can support classification of eligible components into different depreciation categories. Ask your adviser to compare the usable benefit and its timing against study cost, possible limits on losses, state treatment and the effect of an eventual sale.",
    "Get a written study scope and price | Model the usable savings under your facts | Include eventual sale in the comparison",
    "costseg p527 p925",
)
_register(
    "What records do I need to track material participation in a short-term rental?",
    "Keep a dated record of what you and any participating spouse did, which property it served and how long the activity took. Preserve booking messages, invoices, calendars and manager scopes that support the record. Ask your adviser which activities count toward the test you intend to use.",
    "Record date, duration, person and task | Preserve supporting records and distinguish owner from contractor work | Review the applicable participation test",
    "p925 material",
)
_register(
    "Can I buy a short-term rental through a 1031 exchange?",
    "Potentially, if the relinquished and replacement real properties are held for qualifying investment or business use and the exchange is properly structured. Before the first closing, have the tax adviser and intermediary review timing, personal-use plans, holding intent and how furnishings are treated.",
    "Start the exchange review before transferring the old property | Check identification and closing milestones | Separate personal property from exchange real property",
    "exchange basis",
)
_register(
    "How do I allocate the purchase price between land, building, and furniture?",
    "Keep documentation of the relative values of land, buildings and any separately purchased furniture. The allocation determines which basis may be depreciable and helps reconcile the purchase agreement and asset register. Ask your adviser to review the evidence and any closing costs that affect basis.",
    "Gather the appraisal, assessment and inventory | Obtain supportable item values and reconcile to total consideration | Retain the closing disclosure and signed allocation",
    "basis p527",
)
_register(
    "Who pays lodging taxes when I buy an existing Airbnb?",
    "Ask the taxing authority and your closing team which party owes tax for stays, deposits and refunds that straddle the closing. Check platform remittance for each tax and channel. Put responsibility for old filings, outstanding balances and post-close stays in the agreement.",
    "Reconcile bookings, payment dates and prior filings | Confirm who registers, remits and files after closing | Allocate outstanding obligations in the purchase documents",
    "lodging file",
)
_register(
    "Do I need a new lodging tax account after buying a vacation rental?",
    "Ask each state and local tax agency whether the new owner must register or can update an existing registration. Check registration deadlines and filing requirements even when a platform remits some tax. Save written confirmation tied to your ownership entity and address.",
    "Identify the state and local lodging-tax agencies | Get new-owner instructions for the effective date | Compare filings required against the platform’s remittance coverage",
    "lodging entitlement",
)
_register(
    "How does converting a second home to a short-term rental affect depreciation?",
    "When personal property is converted to rental use, federal depreciation generally starts when it is ready and available to rent. Its depreciation basis is generally the lower of adjusted basis and fair market value at conversion. Document the conversion date, separate land and account for any ongoing personal use.",
    "Keep purchase and improvement records and valuation evidence | Record the first date the property was available to rent | Work with your adviser on basis and personal-use tracking",
    "p527 basis",
)
_register(
    "What closing costs should I track when buying a vacation rental?",
    "Keep the closing disclosure and invoices for title, legal, transfer, appraisal, lender, escrow and prepaid items. For books and taxes, distinguish amounts that may add to basis from loan costs, escrow deposits and current expenses. Have your adviser review the closing package.",
    "Save the final disclosure, receipts and loan statement | Record who paid each cost and any seller credit | Separate tax classification from cash-to-close reporting",
    "closing basis",
)
_register(
    "what is considered a short term rental",
    "A short-term rental is a home or unit offered for temporary paid stays. The cutoff can differ across local permits, financing, tax and insurance policies. Start with the city or county definition for the exact address and confirm the other definitions separately.",
    "Look up local rental duration and hosted-use definitions | Check association and policy minimum stays | Decide which definition applies to the specific purchase decision",
    "short entitlement",
)
_register(
    "how much does it cost to furnish an airbnb",
    "Build a room-by-room budget based on the legal guest count and intended positioning. Include mattresses, linens, lighting, kitchen stock, safety equipment, delivery, assembly, taxes and replacement items. Collect bids before underwriting the launch cost.",
    "Price an itemized inventory from multiple suppliers | Include installation and delivery dates | Separate initial spending from recurring replacements",
    "furniture reserve budget",
)
_register(
    "can you airbnb a condo | can you airbnb a tiny house",
    "Possibly. Confirm whether the municipality permits the intended rental for that legal unit, and whether the recorded condominium or land restrictions allow it. For a tiny home, verify dwelling classification and utility approvals. For a condo, check minimum stays, leasing caps and approval requirements.",
    "Verify the permitted dwelling and legal rental status | Obtain governing documents and written association confirmation as applicable | Check lending and coverage eligibility",
    "hoa entitlement financing",
)
_register(
    "how to get a short term rental permit",
    "Identify the agency that regulates the exact address, then ask which permit category applies. Confirm zoning, prerequisite registrations, inspection and renewal rules, owner eligibility, and whether applications are open before you underwrite rental income.",
    "Verify the parcel in the governing jurisdiction’s records | Get the application and checklist from the agency | Confirm whether the old permit can be used after closing",
    "entitlement permit",
)
_register(
    "how to value a vacation rental property | how to value an airbnb business",
    "Value the real estate against comparable sales and separately evaluate the verified operating income and transferable business assets. Reconcile seller receipts and choose a realistic operating expense load. Avoid paying a premium for permits, reviews or reservations unless the buyer can document how they will carry forward.",
    "Separate land and building value, furnishings and any business value | Recast seller cash flow on buyer costs | Verify what rights and operating assets survive closing",
    "appraisal data turnkey",
)
_register(
    "Can existing Airbnb reservations transfer to a buyer? | Can I take over an Airbnb listing or keep its reviews after buying? | can you transfer an airbnb listing to a new owner",
    "Buying the property does not transfer the seller’s Airbnb account or reservations. Airbnb says reservations cannot be moved to a new host or account. Plan the purchase around a new listing and a documented disposition for existing stays, with the current host working directly with Airbnb.",
    "Identify the current listing owner and all future bookings | Contact Airbnb about bookings before choosing the closing date | Price a new listing and review ramp",
    "transfer airroles account",
)
_register(
    "does airbnb cover property damage",
    "Airbnb’s Host Damage Protection may reimburse eligible damage caused by guests during covered Airbnb stays, subject to eligibility, evidence and claims terms. Ask your broker what independent property and liability coverage applies between rentals and to stays booked elsewhere.",
    "Read the program’s eligible loss and claim terms | Keep dated condition and contents records | Review independent coverage with a broker",
    "aircover insurance contents",
)


# Structured comparison details vary by property even where the buyer workflow repeats.
PROPERTY_FACTS = {
    "beachfront condo": (
        "direct beach access and comparable view, floor level and resort amenities",
        "building reserve study, planned assessments, unit water intrusion and common-area repairs",
        "master-policy limits, wind and flood deductibles, and which interior improvements you insure",
        "dues, special assessments, parking costs and corrosion-related repairs",
        "association rental caps, minimum stays, resort-management rules and municipal zoning",
        "building and unit warrantability, master insurance and investor concentration",
        "hoa flood insurance",
    ),
    "mountain cabin": (
        "winter access, view, hot tub, guest capacity and drive time to demand centers",
        "private-road easements, winter access, roof and foundation, and well or septic service",
        "wildfire exposure, emergency access, private-road requirements and coverage for guest amenities",
        "snow removal, private-road work, propane and hot tub maintenance",
        "septic-rated guest capacity, parking and access rules, and any local license restrictions",
        "year-round access, utilities, comparable sales and condition",
        "inspect title insurance",
    ),
    "lake house": (
        "actual water frontage, permitted dock use, swimming access and seasonal boating demand",
        "dock permitting and condition, shoreline erosion, flood exposure and septic capacity",
        "flood, shoreline and dock exclusions, and liability for guest water access",
        "dock and shoreline repairs, winterization, septic service and insurance",
        "shoreline or dock-use conditions, occupancy and parking, and HOA restrictions",
        "documented water access, comparable sales and valuation of non-building improvements",
        "title flood inspect",
    ),
    "ski-in ski-out condo": (
        "actual ski access, reliable lift operations, holiday length-of-stay rules and summer demand",
        "lift or trail access records, association reserves, roof and snow management, and elevator service",
        "master-policy exclusions, water damage, deductibles and loss assessments",
        "association dues, resort charges, seasonal utility costs and off-season vacancy",
        "resort or association management agreements, minimum stays and municipal licensing",
        "warrantability, resort or hotel-style restrictions, comparable sales and off-season underwriting",
        "hoa insurance season",
    ),
    "desert casita": (
        "legal separation, guest privacy, shading, climate control and peak versus hot-weather demand",
        "casita permits, HVAC capacity, roof and drainage, utility metering and guest access",
        "heat and water damage limits, wildfire or flood exposure, and coverage for the detached unit",
        "cooling peaks, water, landscaping, pest service and shade structure upkeep",
        "whether the detached dwelling can rent independently, plus parking and hosted-use rules",
        "legal unit classification, separate access, utility configuration and accepted rent comp type",
        "entitlement inspect insurance",
    ),
    "downtown condo": (
        "walkability, parking, noise, elevator access and exposure to business or event demand",
        "association financials, building security, parking rights, plumbing and elevators",
        "master-policy gaps, interior improvements, tenant or guest activity and loss assessments",
        "building dues, insurance, parking and access costs, and repairs funded by assessment",
        "minimum stays, association caps, guest-access rules and city permit eligibility",
        "project warrantability, reserve or litigation concerns, and lender acceptance of nightly use",
        "hoa insurance markets",
    ),
    "tiny home": (
        "legal guest capacity, site privacy, climate control, on-site amenities and access",
        "legal dwelling classification, foundation or chassis, water and sewer, and egress",
        "dwelling versus movable-unit classification, site liability and replacement cost",
        "utility and wastewater service, small-system repairs, turnover and site rent where applicable",
        "habitable-dwelling approval, zoning, parking, utility approvals and STR licensing",
        "real-property status, foundation, title, legal utilities and comparable sales",
        "entitlement financing inspect",
    ),
    "glamping property": (
        "approved operating season, unit type, bathrooms, guest amenities and site accessibility",
        "land-use permissions, utility and wastewater capacity, access roads and condition of tent or cabin structures",
        "coverage for temporary structures, weather exposure, guest activities and seasonal shutdown",
        "grounds care, common facilities, utilities, staffing and weather-related replacements",
        "campground or lodging use permission, unit counts, health approvals and seasonal restrictions",
        "whether the lender treats the project as residential, land or commercial hospitality",
        "entitlement inspect financing",
    ),
    "duplex": (
        "individual unit layout, separate entrances, privacy, legal guest count and parking per unit",
        "legal unit count, fire separation, shared systems, egress, meters and parking",
        "correct unit count, split uses and coverage for common spaces and simultaneous stays",
        "separate utilities and cleaning, shared systems, exterior upkeep and concurrent turnovers",
        "whether each legal unit can rent separately, owner-occupancy rules, parking and caps",
        "legal two-unit classification, rental income treatment by unit and any owner-occupancy obligation",
        "entitlement financing inspect",
    ),
    "farmhouse": (
        "drive time to demand, layout and capacity, rural setting, and permitted use of outbuildings",
        "roof, foundation, wiring, well and septic, outbuildings, and the approach road",
        "rural fire and emergency access, outbuilding limits, guest use and well or septic exclusions",
        "grounds maintenance, rural utility systems, pest control and service-call travel charges",
        "use of outbuildings, parking and septic limits, and lodging versus event-use permits",
        "condition, acreage, legal accessory uses, utilities and accessible comparable properties",
        "inspect title entitlement",
    ),
    "oceanfront house": (
        "direct shoreline access, tides or seasonal closures, legal guest capacity and outdoor space",
        "storm exposure, erosion, flood elevation, drainage, foundation condition and access",
        "windstorm and flood exclusions, separate deductibles and replacement-cost assumptions",
        "wind and flood premiums, corrosion, storm preparation and exterior maintenance",
        "municipal rental eligibility, coastal overlays, access easements and association rules if any",
        "flood coverage, approved use, condition and comparable sales",
        "flood floodmap inspect",
    ),
    "historic home": (
        "historic district location, legal capacity, preservation constraints and walkability",
        "structural condition, aging wiring and plumbing, egress and preservation limits affecting repairs",
        "replacement cost, ordinance or law coverage and constraints on rebuilding",
        "specialized repair labor, older mechanicals, energy costs and reserve needs",
        "district overlays, permit rules, occupied use approvals and preservation review",
        "appraisal condition, repair requirements and legal use",
        "inspect entitlement insurance",
    ),
}


def _property_answer(question, root):
    query = _normalize(question)
    aliases = {
        "is a cabin a good investment": "is a mountain cabin a good airbnb investment",
        "is a lake house a good investment": "is a lake house a good airbnb investment",
        "is a beach condo a good investment": "is a beachfront condo a good airbnb investment",
        "is buying a beach house a good investment": "is an oceanfront house a good airbnb investment",
    }
    query = aliases.get(query, query)
    for name, facts in PROPERTY_FACTS.items():
        if _normalize(name) not in query:
            continue
        comps, inspection, coverage, expenses, permit, mortgage, sources = facts
        article = "an" if name.startswith(("a", "e", "i", "o", "u")) else "a"
        if query.startswith("is "):
            return _answer(
                f"{article.capitalize()} {name} can work if comparable bookings support the price and your cash survives a slow season. Compare {comps}. Use written costs for {expenses}, and settle any legal-use or condition issues before committing.",
                f"Run a seasonal comp set based on {comps} | Verify {permit} | Price {expenses} in the downside case",
                f"revenue downside {sources}", root,
            )
        if query.startswith("what should i inspect"):
            return _answer(
                f"Include the standard building inspection and document review, then add checks for {inspection}. Ask the inspector to flag where a specialist or local official must verify condition or approvals. Price material findings before your contract deadline.",
                f"Obtain scopes and records addressing {inspection} | Request specialist review for unresolved findings | Determine immediate repair cash and any launch delays",
                f"inspect file {sources}", root,
            )
        if query.startswith("how do i estimate airbnb revenue"):
            return _answer(
                f"Build monthly booked-night and nightly-rate assumptions for similar properties. Match {comps}. For each month, multiply expected booked nights by the achieved room rate and then reconcile platform costs and guest fees separately.",
                f"Screen comparables for {comps} | Estimate monthly bookable nights and rate separately | Verify a weaker season against local booking data",
                "revenue markets", root,
            )
        if query.startswith("can i use a dscr loan"):
            return _answer(
                f"Ask the DSCR lender whether it finances {article} {name} and how it treats {mortgage}. Request a written list of acceptable rental-income evidence at that property. Run your own operating forecast separately from the lender’s calculation.",
                f"Send the lender evidence for {mortgage} | Confirm acceptable rent documentation, fees and reserve terms | Calculate owner cash flow at the quoted payment",
                "dscr appraisal financing", root,
            )
        if query.startswith("what insurance"):
            return _answer(
                f"Request quotes with written permission for guest rentals and review {coverage}. Ask for building or unit coverage, furnishings, liability and interruption terms as appropriate. Confirm the insurer and lender agree on insured ownership and effective dates.",
                f"Review {coverage} with the broker | Confirm deductible and exclusion amounts in writing | Obtain a binder with lender approval",
                f"insurance {sources}", root,
            )
        if query.startswith("what operating expenses"):
            return _answer(
                f"Start with local operating quotes for {expenses}. Include management, cleaning, platform costs and routine repairs, then budget major replacements separately. Use monthly actuals when available because a flat annual estimate can hide seasonal costs.",
                f"Obtain bills or quotes for {expenses} | Separate recurring costs from capital work | Stress-test the highest expense month",
                f"returns reserve {sources}", root,
            )
        if query.startswith("what rental restrictions"):
            return _answer(
                f"For {article} {name}, verify {permit} first. Use the parcel or unit number when requesting written confirmation from governing authorities. Read recorded restrictions and current rules alongside the public permit requirements.",
                f"Request address-specific confirmation of {permit} | Check whether any approval survives a sale | Record application timing and contingencies",
                f"entitlement permit {sources}", root,
            )
        if query.startswith("how do i find reliable revenue comps"):
            return _answer(
                f"Start with listings that share {comps}. Match location and time period, and use booked performance from reliable records where possible. Note owner blocks, blackout dates and unverified rates before deciding how much weight to give a comparable listing.",
                f"Create a comp log with {comps} | Distinguish booked figures from displayed rates and blocked calendars | Compare to actual statements where available",
                "markets revenue data", root,
            )
    return None
