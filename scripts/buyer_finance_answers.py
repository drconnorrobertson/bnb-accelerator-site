"""Financing and insurance answers for the national buyer-question inventory."""

from pathlib import Path
import re


LOAN = ("https://www.consumerfinance.gov/owning-a-home/compare/compare-loan-estimates/", "CFPB guide to comparing Loan Estimates")
HELOC = ("https://www.consumerfinance.gov/ask-cfpb/what-is-a-home-equity-line-of-credit-heloc-en-107/", "CFPB HELOC overview")
FANNIE = ("https://selling-guide.fanniemae.com/sel/b2-3-01/general-property-eligibility", "Fannie Mae general property eligibility")
RENT = ("https://selling-guide.fanniemae.com/sel/b3-3.8-02/rental-income-subject-property", "Fannie Mae rental income from the subject property")
EXPERIENCE = ("https://selling-guide.fanniemae.com/sel/b3-3.8-01/general-rental-income-information", "Fannie Mae requirements for using rental income")
HUD = ("https://www.hud.gov/hud-partners/single-family-handbook-4000-1", "HUD FHA Single Family Housing Policy Handbook")
NAIC = ("https://content.naic.org/consumer/sharing-economy.htm", "NAIC home-sharing insurance guidance")
SURPLUS = ("https://content.naic.org/cipr_topics/topic_surplus_lines.htm", "NAIC surplus lines overview")
FLOOD = ("https://www.floodsmart.gov/flood-zones-and-maps/what-is-my-flood-zone", "National Flood Insurance Program flood-zone guidance")
AIRCOVER = ("https://www.airbnb.com/help/article/2869", "Airbnb Host Damage Protection terms")
DSCR = ("/financing/dscr-loans/", "DSCR loan guide")
CONVENTIONAL = ("/financing/conventional-vs-dscr/", "Conventional and DSCR loan comparison")
CASH = ("/underwriting/cash-needed-to-buy/", "Cash needed to buy")
RESERVES = ("/financing/closing-costs-and-reserves/", "Closing costs and reserves")
QUOTE = ("/underwriting/insurance-quote/", "Insurance quote diligence")
INSURANCE = ("/blog/airbnb-insurance-guide/", "Airbnb insurance guide")

# Each entry gives the decision, then the documents and assumptions to check.
ANSWERS = [
    (
        ("can i get a loan for my airbnb property",),
        "Yes, if a lender accepts the property, borrower and short-term rental use. A conventional investment loan generally depends on the borrower's income and debts. Some DSCR investment lenders qualify a property using an accepted rent measure against its payment. Tell either lender whether the unit is already operating, needs work or will be personally occupied.",
        ["Confirm the lender's accepted property type, insurance, title entity and intended use in writing.",
         "Ask whether the file relies on your personal income, a qualifying rent measure or both.",
         "Ask which approval conditions must be satisfied before your financing contingency can safely expire."],
        [CONVENTIONAL, LOAN],
    ),
    (
        ("can you finance airbnb rentals", "how to finance an airbnb", "how to finance a short term rental", "how to finance an airbnb property"),
        "Buyers can finance the real estate underlying an Airbnb with a loan that allows the intended rental use. Compare personally underwritten investment loans with DSCR products that accept the property's income inputs. Set up a separate budget for any furnishings, reserves and operating cash that would still be due if the house purchase is financed.",
        ["Compare lender pricing using the same price, loan amount and closing date.",
         "Confirm the permitted rental and ownership use, then request the actual qualifying rent documentation.",
         "Separate mortgage proceeds from the cash needed for repairs, launch and the initial operating period."],
        [CONVENTIONAL, CASH],
    ),
    (
        ("how much money do i need to buy an airbnb property",),
        "The down payment is only one part of the cash requirement. Add closing charges and prepaids, repairs and furniture, and cash that stays available after closing for operating reserves. For a hypothetical $400,000 purchase with a quoted 25% down payment, the down payment is $100,000 before any of those other costs.",
        ["Start with the lender's signed or dated scenario and itemized closing estimate.",
         "Obtain written insurance, repair and furnishing figures tied to the address.",
         "Subtract any already-paid earnest money credited at closing to avoid counting it twice."],
        [CASH, RESERVES],
    ),
    (
        ("do i have to tell my mortgage lender if i do airbnb",),
        "Disclose your rental plans when applying for a mortgage and accurately describe who will occupy the home. For an existing mortgage, read the signed occupancy, leasing and notice terms and ask the servicer for a written answer if the proposed arrangement is unclear. A later change in use can require different insurance even when your loan allows it.",
        ["Give the lender the intended owner-use schedule, whole-home or room arrangement, and rental term.",
         "Review the signed note, security instrument and any second-home or investment rider.",
         "Confirm the insurance carrier approved the same use you described to the lender."],
        [CONVENTIONAL, NAIC],
    ),
    (
        ("what type of mortgage can i use to buy a short-term rental",),
        "Compare a conventional investment mortgage with a DSCR investment loan and any applicable portfolio options. A lender may review the borrower, rental-income evidence and the property's eligibility differently for each. A genuine primary or second home has its own occupancy and use conditions, which your plans must meet.",
        ["Get scenarios for the intended use from lenders that will underwrite the property's actual type.",
         "Request the quoted payment, fees, reserve requirement and prepayment policy on each option.",
         "Make sure the qualifying rent or borrower income remains adequate if a key underwriting input changes."],
        [CONVENTIONAL, LOAN],
    ),
    (
        ("how much down payment do i need for a short-term rental", "how much down payment for investment property"),
        "Set the down payment from a lender quote tied to the occupancy, loan program, unit count, property value and borrower file. If the lender uses a loan-to-value cap of 75% on a qualifying $400,000 value, the maximum loan is $300,000. The remaining $100,000 purchase price and any closing charges still need funding.",
        ["Ask which value the lender uses if the appraisal is below the contract price.",
         "Check whether a different unit count, condominium project, credit profile or collateral classification changes that leverage.",
         "Count closing costs, required reserves and launch costs separately."],
        [FANNIE, CASH],
    ),
    (
        ("how much down payment for a vacation home",),
        "Vacation-home financing depends on whether the lender approves a genuine second-home occupancy. Give the lender the actual personal-use and rental plans and price the approved occupancy category. If a property you plan to run as an STR requires an investment loan, use that program's lower of price or appraised value and quoted leverage to calculate your cash.",
        ["Ask the lender to classify the proposed occupancy before you set the offer price.",
         "Confirm whether the property is subject to a rental pool or other management agreement.",
         "Compare actual upfront cash and monthly payments under eligible quotes."],
        [FANNIE, CONVENTIONAL],
    ),
    (
        ("do lenders use gross or net airbnb revenue for a dscr loan",),
        "DSCR rental income is the amount a particular lender accepts for its calculation. Depending on the product, the lender may use an appraisal rent schedule, verified short-term rental history or another supported forecast, and may discount that amount. Ask what goes in the denominator as well, since taxes, insurance or association dues can affect the lender's payment calculation.",
        ["Ask for the written qualifying rent calculation and any discount applied to the source.",
         "Confirm whether the payment calculation includes taxes, insurance and association dues.",
         "Use actual operating expenses in a separate investor pro forma even if the lender omits them."],
        [DSCR, RENT],
    ),
    (
        ("what dscr ratio do short-term rental lenders require",),
        "There is no universal minimum DSCR for a short-term rental loan. Lenders set program thresholds and can link them to pricing or leverage. If a lender accepts $3,600 of monthly rent against its defined $3,000 monthly payment, the calculated DSCR is 1.20. Get that lender's written threshold before relying on the result.",
        ["Request the minimum ratio and any pricing or leverage changes at adjacent thresholds.",
         "Confirm how the lender calculates both qualifying rent and the property payment.",
         "Rerun the scenario with a lower approved rent and a higher real insurance quote."],
        [DSCR, CONVENTIONAL],
    ),
    (
        ("can i use fha financing if i live in part",),
        "FHA loans are generally for principal residences. Occupying one unit of an eligible property can satisfy the owner-occupancy part of FHA underwriting. Proposed hotel or transient use is a separate issue under HUD's rules, so get written FHA-lender confirmation for your unit count and actual stay lengths before making an offer that relies on Airbnb income.",
        ["Give the FHA lender the unit layout, which unit you will occupy and the intended lease lengths for each other unit.",
         "Ask whether HUD's hotel and transient-use agreement applies and request the relevant program language.",
         "Verify zoning and run the deal on any long-term rents the lender accepts if nightly revenue is disallowed."],
        [HUD, RENT],
    ),
    (
        ("can i use a heloc to buy a short-term rental", "how to use a heloc to buy a rental property"),
        "A HELOC draw can provide some purchase funds if both lenders accept the arrangement. The debt is secured by the property behind the line, so a weak rental can put that existing property at risk. Model the HELOC payment as well as the new mortgage and have the purchase lender confirm how the draw affects qualification and reserves.",
        ["Confirm what property secures the line, the current draw limit and the payment after the draw period.",
         "Disclose the source and payment to the purchase lender before treating the funds as eligible.",
         "Stress-test a variable rate increase and several months without short-term rental income."],
        [HELOC, CASH],
    ),
    (
        ("can i finance airbnb furniture and renovations",),
        "Possibly. A mortgage usually funds eligible real estate acquisition costs. A renovation loan may cover documented eligible work, while movable furniture may need its own funding. Confirm which costs qualify and when funds are released so the project can pay deposits and keep operating reserves through launch.",
        ["Split construction, appliances, movable furniture and operating supplies into separate project-budget lines.",
         "Get written draw, inspection and reimbursement terms for each eligible work item.",
         "Carry payments on any furniture debt in the cash-flow model and keep a contingency for pre-reimbursement costs."],
        [CASH, ("/guides/str-furnishing-design-guide/", "Short-term rental furnishing and design guide")],
    ),
    (
        ("can i buy a vacation rental through an llc with a conventional mortgage",),
        "Many agency-backed conventional loans generally use eligible individual borrowers or another permitted structure, so an LLC cannot assume it can borrow or hold title under the quote. Some portfolio and business-purpose investment lenders accept LLC title and may require a personal guarantee. Confirm title and guarantee terms in writing before signing or transferring a property.",
        ["Ask the lender who must sign the note and which entity may take title at closing.",
         "Check for a personal guarantee and have counsel review any proposed later transfer.",
         "Align the lender, purchase contract, title documents and insurance named insureds."],
        [CONVENTIONAL, FANNIE],
    ),
    (
        ("do i need landlord experience to qualify for an airbnb loan",),
        "It depends on the program. Prior property-management experience may change whether a lender can apply qualifying rent as income or only against the subject property's payment. Some lenders will consider first-time investors under separate terms. Ask what happens to your actual file if the lender counts no prior experience.",
        ["Ask which history counts as management experience and what records establish it.",
         "Confirm how much qualifying rent the lender credits toward approval and where it appears in the calculation.",
         "Get a price and reserve quote using your actual experience, unit count and intended use."],
        [EXPERIENCE, DSCR],
    ),
    (
        ("what credit score do i need for a short-term rental loan",),
        "The minimum credit score and pricing tiers depend on the program and the rest of the file. Lenders may consider credit alongside leverage, reserves, occupancy and the kind of property. Ask a lender to compare the terms you qualify for at your current score with the next applicable tier before changing your offer or cash allocation.",
        ["Ask which scoring model and borrower score the lender uses.",
         "Check whether your score changes points, leverage, reserves or product eligibility.",
         "Compare actual loan pricing and terms instead of relying on an advertised minimum score."],
        [FANNIE, LOAN],
    ),
    (
        ("how much cash do lenders require in reserve for an airbnb mortgage",),
        "Get the lender's required months of reserves and the dollar amount of its defined monthly payment. Some programs also consider other financed properties and the liquidity of each account. Reserve money must generally still be available after closing, while your operating reserve should also cover costs a lender may leave out.",
        ["Ask the lender to show the payment components, required months and minimum balance.",
         "Confirm which assets count, any valuation adjustments and whether borrowed funds are eligible.",
         "Reconcile the post-close balances after down payment, closing costs and near-term repair bills."],
        [RESERVES, FANNIE],
    ),
    (
        ("can i get a mortgage on an airbnb with unpermitted bedrooms",),
        "Possibly, depending on the lender, appraiser and local authority. Unpermitted rooms can be excluded from valuation, require corrections or make financing unavailable. Value the property on approved sleeping space and qualifying income, then verify whether any compliance work is needed before the lender or insurer will accept it.",
        ["Get local permit and occupancy records for sleeping spaces, egress and any completed additions.",
         "Tell the lender and insurer which rooms lack approval and ask for their conditions in writing.",
         "Recalculate value and legal guest capacity excluding disputed rooms while seeking any cure."],
        [FANNIE, QUOTE],
    ),
    (
        ("what documents do lenders accept as proof of vacation rental income",),
        "Ask the lender which program and documentation path applies. For an eligible one-unit investment purchase under Fannie Mae's current short-term rental rule, the lender uses a long-term-rental Form 1007 or validated short-term rental comparables from an MLS or property management company. Seller payouts help with purchase diligence. Fannie Mae's refinance documentation follows a different path, and DSCR lenders set their own requirements.",
        ["Ask the lender to confirm the program, current housing payment evidence and legal-use evidence for the exact property.",
         "For validated purchase comparables, confirm the lender will retain data on three relevant properties with rates, days rented and relevant use factors.",
         "Review the lender's qualifying calculation and track seller booking records separately from the loan file requirements."],
        [("https://selling-guide.fanniemae.com/sel/b3-3.8-03/rental-income-subject-property-short-term-rental", "Fannie Mae short-term rental income documentation"), DSCR],
    ),
    (
        ("what happens if an airbnb appraisal comes in below my offer",),
        "A below-contract appraisal may lower the permitted loan amount and increase the cash you need at closing. Ask the lender to recalculate terms at the appraised value, then check your contract for deadlines and options to renegotiate, pay the gap or exit. Provide documented corrections or comparable sales if the lender offers a reconsideration process.",
        ["Ask for revised loan and cash-to-close conditions at the appraised value.",
         "Review the financing and appraisal clauses and notice deadlines with your agent or closing counsel.",
         "Test the return using the revised cash requirement before promising to fund an appraisal gap."],
        [FANNIE, CASH],
    ),
    (
        ("can i close a dscr loan before the property has an active airbnb listing",),
        "Some DSCR loan programs accept new or unseasoned rentals using lender-approved market rent evidence. Others require documented short-term operations. Confirm the approved income input, permit requirements and conditions before making an offer that depends on future revenue. Run an operating model that allows for ramp-up after closing.",
        ["Ask if the program accepts a market-rent appraisal, local STR report or other forecast and whether it discounts the result.",
         "Ask whether a license, furnishings, operating history or a certain condition must be in place by funding.",
         "Budget lender reserves plus holding and launch expenses during the period without bookings."],
        [DSCR, RESERVES],
    ),
    (
        ("can i qualify for a short-term rental mortgage if i am self-employed",),
        "Yes, if an eligible lender can document your qualifying income or the property meets an alternative investment program's requirements. A conventional lender may assess tax returns, business income trends and the effect of taking cash out of the business. A DSCR lender will have separate credit, collateral, liquidity and rent-evidence requirements.",
        ["Disclose your business ownership, income history and any recent decline or change in business structure.",
         "Ask what tax returns, financial statements and business liquidity records the lender requires.",
         "Compare the full costs and terms of borrower-income and rental-income-based programs."],
        [CONVENTIONAL, LOAN],
    ),
    (
        ("can i buy an airbnb using equity from a rental i already own",),
        "If an equity lender offers financing on your current rental, a HELOC, home equity loan or cash-out refinance may provide purchase funds. Each creates or changes a lien on the existing property. Compare total portfolio payments and cash reserves after the transaction, especially if one rental has a seasonal shortfall.",
        ["Check whether the equity lender lends on the existing rental type and what your net proceeds would be.",
         "Ask the purchase lender how it treats the source of funds and added monthly payments.",
         "Stress-test both properties together with vacancy, repairs and any variable interest rate."],
        [HELOC, CASH],
    ),
    (
        ("how to buy an airbnb with no money down", "how to buy a vacation rental with no money down", "how to buy an airbnb with no money"),
        "Most investment purchases require approved equity or another documented source of funds. A partner contribution or permitted seller financing might reduce the amount you put down personally, but it brings repayment, shared ownership or lender approval requirements. Build a fully funded purchase and launch budget before relying on a low-cash structure.",
        ["Confirm which borrower or partner is providing the equity and whether the purchase lender accepts that source.",
         "Disclose any secondary financing and review repayment and ownership terms with counsel.",
         "Verify that reserves, repairs, insurance and launch costs remain funded after closing."],
        [CASH, RESERVES],
    ),
    (
        ("can i get short-term rental insurance before closing",),
        "Yes. Get an address-specific quote during diligence and ask the broker when it can be bound to start at closing. Give the broker your proposed guest use, ownership entity, planned renovations and amenities. A quote can carry an expiry or inspection condition, so confirm binding terms with your lender and title team before removing contingencies.",
        ["Ask the broker for a quote naming the proposed insured and showing explicit short-term rental use.",
         "Confirm the effective date, mortgagee information, inspection requirements and any open conditions.",
         "Obtain written evidence of bound coverage accepted by the lender before funding."],
        [QUOTE, NAIC],
    ),
    (
        ("how do i compare short-term rental insurance quotes before buying",),
        "Ask brokers to price the same address, annual rental use and occupancy using comparable limits and deductibles. Compare building replacement cost, liability, rental-income coverage, endorsements and exclusions together. A less expensive quote can carry a larger storm deductible or an exclusion for a central amenity.",
        ["Compare actual policy forms and endorsements, including how guest injuries and guest damage are handled.",
         "Show storm deductibles in dollars using the quoted basis and check who pays if an HOA policy applies.",
         "Check insurer eligibility with the lender and record premium, fee and deductible amounts in the pro forma."],
        [QUOTE, NAIC],
    ),
    (
        ("do i need separate flood insurance for a vacation rental",),
        "A lender may require flood insurance, especially for a qualifying mortgage on a building in a Special Flood Hazard Area. Many property policies exclude flooding, so independently price the exposure even if a lender does not require it. Ask whether the quoted policy covers the building, contents or any rental-income loss and when coverage can take effect.",
        ["Get the lender's flood determination for the building, along with the current FEMA map for context.",
         "Compare private and NFIP options where available, including rental use, limits, deductibles and effective dates.",
         "For a condo, review association coverage and any remaining exposure for the unit and contents."],
        [FLOOD, QUOTE],
    ),
    (
        ("how do i estimate insurance costs for a coastal airbnb",),
        "Build the coastal insurance estimate from property, liability, wind and flood quotes for the exact address and short-term use. A separate wind or flood policy may be needed depending on the forms available. Include the combined premiums, fees and the largest applicable deductible when setting post-close reserves.",
        ["Give brokers the roof age, construction and relevant wind mitigation or elevation records.",
         "Ask whether named-storm, wind and flood coverage are included, and convert percentage deductibles into dollars.",
         "For association properties, reconcile the master policy, unit obligations and any loss-assessment coverage."],
        [QUOTE, FLOOD],
    ),
    (
        ("does vacation rental insurance cover loss of rental income after storm damage",),
        "It can, if the policy includes rental-income or business-income coverage and the facts satisfy its trigger. Many forms require covered direct physical damage and apply a waiting period, limit or restoration period. An evacuation or loss of access can have different requirements from direct storm damage. Read the actual terms before treating income as protected.",
        ["Ask the broker to identify the covered damage trigger, relevant storm exclusions and waiting period.",
         "Confirm the insurer's method for valuing lost income, the time limit and which booking records it requires.",
         "Model downtime and canceled reservations that would fall outside the policy."],
        [INSURANCE, QUOTE],
    ),
    (
        ("what insurance should i ask an airbnb property manager to carry",),
        "Ask for coverage relevant to the manager's actual duties. Common checks include general liability, professional liability and workers' compensation where applicable. For a manager handling funds or access systems, ask about crime and cyber coverage as well. Have your broker review the certificate and any required endorsements against the contract and the owner's coverage.",
        ["Request a current certificate and verify the name, business activities, limits and policy dates.",
         "Ask for any additional-insured endorsement required by the agreement and who verifies subcontractor insurance.",
         "Confirm who reports claims and how your own policy responds when a manager or vendor causes a loss."],
        [QUOTE, ("/guides/str-property-management-sop/", "Property management responsibilities")],
    ),
    (
        ("how do wildfire zones affect the cost of owning a vacation rental",),
        "Wildfire exposure can affect replacement-cost premiums, carrier availability, deductibles and mitigation costs. Confirm whether a broker can bind short-term rental coverage at the address and price any required roof, vegetation or access improvements. Budget for interruptions, renewals and the possibility that a future property buyer faces the same financing constraint.",
        ["Obtain an insurance quote for the exact address and document any required mitigation or inspections.",
         "Check evacuation access, response access and vegetation management with local authorities and the insurer.",
         "Run a higher renewal premium and a longer operating interruption in your downside model."],
        [QUOTE, SURPLUS],
    ),
    (
        ("what exclusions should i look for in a vacation rental insurance policy",),
        "Start with the short-term rental use and any business or vacancy exclusions, then review exclusions for natural hazards and guest amenities. Read the policy definitions and endorsements together. Ask the broker to show in writing where a representative loss would be covered, limited or excluded.",
        ["Check guest-caused damage, theft, pool or hot-tub liability, pets, and direct or off-platform bookings.",
         "Review exclusions and deductibles for flooding, wind, water backup and other relevant hazards.",
         "Confirm how association coverage and rental-income limits apply to the proposed ownership and booking channels."],
        [NAIC, QUOTE],
    ),
    (
        ("how do i underwrite an airbnb if insurance is only available through a surplus-lines carrier",),
        "First confirm that the lender accepts the carrier and policy. Budget the full premium, broker charges, surplus lines taxes and the largest deductible shown in the policy. Inspect exclusions and renewal conditions closely, then test the cash flow if pricing increases. Surplus lines usually lack the state guaranty-fund protection available in the admitted market.",
        ["Verify the broker and insurer's eligibility with the state insurance department as appropriate.",
         "Get the full quote and proposed form, including taxes, fees, deductibles and any required inspections.",
         "Run renewal and replacement scenarios before relying on the quoted terms for your whole hold period."],
        [SURPLUS, QUOTE],
    ),
    (
        ("how much does airbnb insurance cost",),
        "Use written quotes for the address, intended hosting frequency and amenities. Model annual premiums plus taxes or fees, then record deductibles separately as potential cash exposure. Price any flood, wind, business personal property or rental-income coverage separately if the base property quote leaves it out.",
        ["Quote the same use and limits with multiple brokers and record the effective dates.",
         "Ask which rate depends on roof condition, association coverage or planned property improvements.",
         "Add quoted recurring costs to projected cash flow and hold enough cash to absorb a plausible deductible."],
        [QUOTE, NAIC],
    ),
    (
        ("does airbnb cover property damage",),
        "Airbnb's Host Damage Protection can reimburse eligible losses caused by guests under its terms and claim process. It is separate from host liability insurance and from the insurance you arrange for the property. Before buying, plan for damage or downtime that the Airbnb program or your policy will leave with you.",
        ["Read the current Host Damage Protection terms, exclusions, deadlines and documentation requirements.",
         "Ask your property insurer how it treats guest-caused damage and stays booked outside Airbnb.",
         "Keep an initial inventory and condition record with purchase receipts and dated photos."],
        [AIRCOVER, INSURANCE],
    ),
]

PROPERTY_ANSWERS = {
    "beachfront condo": (
        "Ask the DSCR lender to review the building, master policy, reserves, short-stay use and any condo-hotel features before ordering the appraisal. The useful rent estimate is for the actual unit type and project, and the lender must also allow the building itself.",
        "Get the master policy and price unit coverage for the interior and contents, rental liability, loss assessment and damage or income exposure that the association leaves with you. Check unit versus master wind and flood deductibles and confirm how any loss is assessed.",
        "obtain the declaration, budget, master policy and current special-assessment information",
        "confirm deeded parking and legal beach access if those features drive the booking model",
    ),
    "mountain cabin": (
        "Ask whether the lender will accept the cabin's access, utilities and permitted sleeping capacity. Match rent comps to legally usable bedrooms and comparable winter access. An appraiser's estimate built from a cabin guests can reach year-round can overstate a steep-road property's income.",
        "Get a short-term rental quote that addresses winter access, wildfire exposure where relevant, heat, freeze-related water damage and wood-burning equipment if present. Confirm whether a private access road or seasonal closure changes insurer requirements.",
        "document legal access, road maintenance responsibility, septic records and winter operating history",
        "request written lender or carrier requirements for a cabin dependent on private access or private utilities",
    ),
    "lake house": (
        "A lake house may qualify if the lender accepts the dwelling and documented rental income. Ask the appraiser and lender how they treat deeded access, a dock permit and seasonal roads. Value the house without dock-related income or amenities whose rights will not transfer.",
        "Confirm whether the rental policy covers the dock, waterfront liability and any guest use of watercraft. Quote flood insurance separately where appropriate and verify any exclusions for ice, water or damage to structures over water.",
        "verify the written access and dock rights, including transfer conditions and the party responsible for maintenance",
        "match appraiser assumptions or insurance terms to the rights guests will actually have after closing",
    ),
    "ski-in ski-out condo": (
        "Find out whether the lender accepts the project's transient use and any hotel desk, rental pool or resort restrictions. Calculate lender rent using the unit's documented access and available weeks, then model off-season dues, assessments and low booking periods separately.",
        "Review the master policy first, then quote short-term rental coverage for the unit interior, belongings, liability and rental-income interruption. Ask whether water from adjacent units, freeze damage and loss assessments are subject to separate terms.",
        "obtain the association's rental terms, dues, insurance documents and current assessments",
        "verify whether owner-use blocks, rental-pool participation or snow access affect the proposed operating plan",
    ),
    "desert casita": (
        "First tell the lender whether the casita is the principal residence on its own parcel, a legal accessory unit or an accessory structure. Ask which income the appraisal and loan can recognize based on approved occupancy, utility service and separate booking rights.",
        "Ask the broker to quote the actual legal dwelling and its role in the rental. Describe separate entrances, shared utilities, distance from fire services and any outdoor equipment. Ask about perils such as flash flooding, which may require separate coverage.",
        "document lawful dwelling use, the legal address and how electricity, water and wastewater service the unit",
        "verify income eligibility or coverage for the structure as built and for the actual guest use",
    ),
    "downtown condo": (
        "A downtown condo needs both a unit loan review and project approval. Give the lender the condo declaration, project questionnaire, financials and intended rental duration. Screen for transient-use and building characteristics the lender excludes first, before paying for a unit appraisal.",
        "Start with the association's master policy and governing documents, then quote an owner policy that permits paying guests. Coordinate building versus unit responsibility for interior water damage, liability in common areas, contents and association deductible assessments.",
        "confirm building rental terms, any front-desk arrangement, HOA finances and master insurance details",
        "tie the financing or unit policy to the specific project and unit rather than relying on a generic condo quote",
    ),
    "tiny home": (
        "The first lending question is what collateral the lender can take. Confirm whether the house is permitted on owned land and classified as real property or titled separately as a movable unit. The appropriate loan and acceptable appraiser comps may change with that classification.",
        "Tell the broker whether the tiny home is permanently attached to owned land, on wheels or on a leased site, and whether paid guests will use it. Ask about separate coverage for moving the unit, if relevant, and confirm that guest liability applies at the actual site.",
        "collect the certificate of occupancy or applicable title, foundation details and any lot lease",
        "ask the lender or broker to confirm coverage or eligibility for the exact structure and legal classification",
    ),
    "glamping property": (
        "Start with the collateral category. Several campsites, movable tents or domes and a common bathhouse may need land, commercial hospitality or another specialty underwriting approach. Ask the lender which improvements and sources of revenue it will recognize before pricing the business.",
        "Get a broker who can address the actual lodging structures, whether tents or domes remain erected year-round, and guest use of the shared site. Discuss fire, storm, cooking, trail and common-area liability exposures and separate coverage for equipment if needed.",
        "inventory every lodging structure, utility and shared facility with permit and site records",
        "obtain written treatment for temporary structures and for guest activities beyond overnight lodging",
    ),
    "duplex": (
        "A duplex may qualify for a DSCR loan when the lender accepts two-unit collateral and the intended use of both units. Build the application from legal unit counts and actual use. Check whether one lease, two separately supported rent figures or a mixed nightly and long-term arrangement is eligible.",
        "Describe each unit's exact use and whether either one is owner-occupied or long-term leased. Ask how liability and property coverage apply to shared areas, common equipment and a loss in one unit that makes the other unavailable.",
        "verify both unit approvals, separate entrances, utility arrangements and occupancy plans",
        "ask how mixed use across the two units changes lender documentation or the proposed policy",
    ),
    "farmhouse": (
        "Ask whether the lender will treat the farmhouse as residential collateral at its acreage and intended use. Barns, outbuildings and any event or farm activity complicate the review, so separate the rent of the approved dwelling from revenue the appraisal or program may reject.",
        "Quote the rental residence and inventory any guest-accessible outbuildings or land separately. Disclose animals, agricultural operations and events if present, since each may change the policy needed. Get a replacement-cost quote appropriate for the older structure.",
        "record acreage, outbuildings, private utilities, guest activities and separately permitted uses",
        "ask the lender or broker whether any farm or event exposure needs separate treatment",
    ),
}


def finance_answer(question, topic, root):
    """Return an answer and evidence links for a recognized finance or risk question."""
    if topic not in {"Financing", "Insurance", "Insurance and risk"}:
        return None

    def verified(links):
        return [
            (url, label)
            for url, label in links
            if not url.startswith("/") or (Path(root) / url.strip("/") / "index.html").is_file()
        ]

    normalized = question.lower().strip().rstrip("?.")
    property_match = re.fullmatch(
        r"(?:can i use a dscr loan to buy|what insurance do i need before buying) "
        r"(?:a|an) (.+) as a (?:short-term rental|vacation rental)", normalized,
    )
    if property_match and property_match[1] in PROPERTY_ANSWERS:
        finance, insurance, main_check, followup = PROPERTY_ANSWERS[property_match[1]]
        property_checks = [main_check.capitalize() + ".", followup.capitalize() + "."]
        if topic == "Financing":
            property_checks.append("Get a term sheet using the lender's actual rent basis and payment calculation.")
            return finance, property_checks, verified([DSCR, FANNIE])
        property_checks.append("Get a binder for the proposed owner, actual use and closing date.")
        return insurance, property_checks, verified([QUOTE, NAIC])

    for prefixes, answer, checks, links in ANSWERS:
        if any(normalized == prefix or normalized.startswith(prefix + " ") for prefix in prefixes):
            return answer, checks, verified(links)
    return None
