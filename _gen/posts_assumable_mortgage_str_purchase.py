#!/usr/bin/env python3
"""STR acquisition decision when a seller advertises an assumable mortgage."""

from pathlib import Path

import blog

EDITORIAL = Path(__file__).resolve().parents[1] / "content/str-assumable-mortgage-decision.fragment"


POSTS = [{
    "slug": "buy-str-with-assumable-mortgage",
    "title": "Can You Buy an STR With an Assumable Mortgage?",
    "title_tag": "Buy an STR With an Assumable Mortgage? | BNB Accelerator",
    "h1": "Can you buy a short-term rental with an assumable mortgage?",
    "description": "Before buying an STR with the seller's mortgage, test actual assumption approval, investment use, equity-gap cash, closing time, and return versus a new loan.",
    "date": "2026-09-24",
    "modified": "2026-12-12",
    "editorial": EDITORIAL.read_text(encoding="utf-8"),
    "category": "Financing",
    "lead": "Possibly, but an advertised low-rate mortgage is not an approved financing plan for a short-term-rental buyer. The existing loan must permit an assumption, its servicer must approve you and your intended use, and you must fund the difference between the purchase price and the remaining loan balance. A low payment can still produce a weak deal if the required cash consumes your furnishing and reserve budget or if the assumption cannot close on time. Treat the seller's loan as an option to verify, then underwrite the same STR with a new investment-property loan so the purchase does not depend on an unconfirmed exception.",
    "sections": [
        ("Verify that this loan can be assumed for your intended STR use", [
            "Request the current mortgage statement, original loan documents, assumption disclosure, loan type, servicer contact, payoff or balance, and seller authorization to ask the servicer about the process. A listing that says 'assumable' is not a commitment to approve this buyer. The <a href=\"https://www.consumerfinance.gov/owning-a-home/loan-estimate/\" rel=\"noopener\">Consumer Financial Protection Bureau's Loan Estimate explainer</a> says most loans do not allow assumptions and that even a loan allowing them may require conditions. Ask the servicer for its current written eligibility, credit review, fees, property-use rules, required documents, timeline, and seller release process.",
            ("callout", "Found an STR candidate advertised with a low-rate assumable loan? <a href=\"/apply/\">Book a BNB Accelerator acquisition call</a> to compare approval risk, the cash gap, and a conventional purchase path before making an offer."),
            "Be explicit that you intend to buy the property as a short-term-rental investment, not to occupy it as a principal residence, if that is your plan. A seller's FHA or VA loan does not itself prove an investor buyer can assume it on the advertised terms. <a href=\"https://www.benefits.va.gov/HOMELOANS/purchasecashout.asp\" rel=\"noopener\">VA's home-loan guidance</a> says VA-guaranteed loans are assumable when the person assuming qualifies; its purchase guidance also discusses residence requirements for new VA-backed purchases. Assumption and occupancy questions can depend on the particular loan and buyer, so have the servicer and qualified lender apply the current rules to this transaction. Never claim an owner-occupied purpose to obtain an investment property.",
            ("table", ["Gate", "Ask for", "If not confirmed"], [
                ["Loan can transfer", "Servicer's written assumption terms and loan documents", "Price a new investment loan"],
                ["Buyer and intended use qualify", "Servicer review of buyer, entity, occupancy and STR plan", "Do not price the low rate into your offer"],
                ["Seller released", "Written release-of-liability procedure", "Address seller objection or choose another path"],
                ["Closing fits contract", "Document list and expected approval milestones", "Protect the financing and closing contingencies"],
            ]),
        ]),
        ("Calculate the cash gap before admiring the rate", [
            "The buyer normally must cover the difference between the sale price and assumed loan balance, in addition to transaction costs. <a href=\"https://www.consumerfinance.gov/consumer-tools/mortgages/answers/key-terms/\" rel=\"noopener\">CFPB's mortgage definitions</a> explain that this difference is paid with the buyer's cash or another loan and that the buyer must qualify for the assumption. Secondary financing is not automatic: ask the servicer whether it is allowed, then obtain an actual quote and include its payment. Do not describe an assumption as a low-down-payment route until the gap is calculated.",
            "Illustrative only: a $600,000 purchase with $360,000 remaining on the seller's loan creates a $240,000 price-to-balance gap before closing costs, furnishing, permits, repairs, and reserves. If the buyer has $260,000 available, using nearly all of it to bridge the gap could leave too little to launch or withstand a slow season. The example is arithmetic, not a market quote or recommended leverage. Compare it with the <a href=\"/underwriting/cash-needed-to-buy/\">full cash-needed-to-buy ledger</a> and keep an operating reserve after closing.",
            "Ask whether the existing loan has mortgage insurance, an escrow account, a remaining term shorter than you expected, arrears, or other payments not captured by the advertised interest rate. Compare total monthly debt service, cash at closing, reserves remaining, and the sale price with a new loan—not only the coupon rate. The <a href=\"/financing/conventional-vs-dscr/\">conventional-versus-DSCR guide</a> can frame the alternative financing quote.",
        ]),
        ("Underwrite the property independently of the financing hook", [
            "The mortgage assumption does not establish that the parcel may operate as an STR. Verify local permission, association rules, insurance, seller revenue records, comparable bookings, and launch costs just as you would on a property financed conventionally. Build a downside case with conservative occupancy and a realistic first-month launch schedule. A low inherited loan payment cannot cure a property with unavailable licenses or weak demand.",
            "Run two complete purchase models at the same price. In the assumption case, use the approved balance, remaining term, actual payment, equity gap, fees, and any second-lien quote. In the new-loan case, use the lender's actual investment-property offer, down payment, closing costs, and reserves. Then test both at a lower supported STR revenue level. If the assumption case is only attractive because you ignore the extra cash tied up, the new loan may better preserve liquidity even at a higher rate. Conversely, a verified assumption can improve cash flow when the gap and timing fit the buyer's capital plan.",
            "Ask the seller whether the price already includes a premium for the low-rate loan. If so, separate the value of the real estate from the value of financing you may never receive. Compare a similar legally permitted STR candidate without an assumption. The <a href=\"/blog/str-maximum-offer-price-from-revenue/\">maximum-offer-price framework</a> is useful for setting a ceiling that survives either loan path.",
        ]),
        ("Make an offer that survives a rejected assumption", [
            "Proceed when the servicer has confirmed the path and intended use, your qualification and equity-gap funds are credible, the closing window is workable, and conservative STR economics clear your hurdle. Renegotiate when the cash gap is larger than advertised, the seller priced in an unapproved loan benefit, or extra approval time and fees reduce the value. Delay while the servicer's property-use or secondary-financing answer is unresolved within a protected contract period.",
            "Reject the loan strategy if the servicer will not approve an investor assumption, the seller cannot obtain an acceptable release, or the gap would exhaust your launch and downside reserves. You may still buy the property with a separately approved loan if the price and STR plan stand on their own. Before bidding, get the servicer's written checklist and an investment-loan backup quote, then compare both on all-in cash and stress-tested return. <a href=\"/apply/\">Book a call to evaluate this STR purchase and its financing fallback</a>. BNB Accelerator cannot guarantee assumption approval, permits, financing, revenue, or results. This article is educational, not legal, lending, tax, or investment advice; confirm the transaction with qualified professionals.",
        ]),
    ],
    "faqs": [
        ("Can an investor assume the seller's mortgage to buy an Airbnb?", "Possibly, depending on the particular loan and servicer's current rules. Disclose the planned investment and STR use, and obtain a written answer before relying on the assumption."),
        ("Is an assumable mortgage a low-down-payment way to buy an STR?", "Not necessarily. You must fund the difference between sale price and remaining loan balance, plus closing, launch and reserve needs, with cash or approved secondary financing."),
        ("Can I assume a seller's VA loan for an STR?", "VA says guaranteed loans are assumable when the assuming person qualifies. Whether this buyer and intended use qualify must be confirmed with the loan servicer under the current rules; do not infer approval from the seller's loan type."),
        ("What if the assumption is denied after I make an offer?", "A purchase contract should address the financing contingency and a realistic backup loan path. Ask local counsel and your agent to structure deadlines before committing earnest money."),
    ],
    "related": [
        '<a href="/financing/conventional-vs-dscr/">Compare new investment loans</a>',
        '<a href="/underwriting/cash-needed-to-buy/">Calculate all cash needed</a>',
        '<a href="/blog/str-maximum-offer-price-from-revenue/">Set a maximum offer price</a>',
        '<a href="/blog/str-mortgage-preapproval-before-property/">Prepare financing before the search</a>',
    ],
    "cta_h": "Do not buy a rate without buying a sound STR",
    "cta_p": "We can assess the property's legal STR path, equity gap, assumption risk, backup loan, and conservative return together.",
}]


if __name__ == "__main__":
    blog.build(POSTS)
