"""Address-level eligibility, closing, and operating evidence for buyer questions."""

from pathlib import Path
import re


SOURCES = {
    "rules": ("/regulations/", "State and local short-term rental starting points"),
    "parcel": ("/blog/parcel-jurisdiction-str/", "How to verify parcel jurisdiction"),
    "permit": ("/underwriting/permit-transfer/", "Permit transfer verification"),
    "hoa": ("/underwriting/hoa-restrictions/", "Association restrictions review"),
    "title": ("/blog/title-commitment-before-buying-str/", "Title commitment review"),
    "wait": ("/blog/permit-pending-due-diligence-extension/", "Due diligence extension for a pending permit"),
    "check": ("/blog/str-due-diligence-checklist/", "Short-term rental acquisition checklist"),
    "seller": ("/underwriting/seller-financials/", "Seller financials verification"),
    "book": ("/blog/future-booking-calendar-value/", "Future bookings and valuation"),
    "bookings": ("/blog/seller-new-str-bookings-during-escrow/", "Handling seller bookings during escrow"),
    "handoff": ("/guides/bnb-turnkey-management-handoff/", "Turnkey management handoff"),
    "manager": ("/blog/assign-str-management-contract-sale/", "Management contract assignment review"),
    "furnish": ("/blog/furnishings-buying-short-term-rental/", "Furnishings purchase inspection"),
    "septic": ("/blog/septic-system-inspection-short-term-rental/", "Septic inspection before purchase"),
    "pool": ("/blog/pool-inspection-short-term-rental/", "Pool inspection before purchase"),
    "noise": ("/blog/str-complaint-permit-revocation/", "Complaint history and permit due diligence"),
    "value": ("/revenue-projections/", "Build a supported rental revenue projection"),
    "appraisal": ("/field-guides/appraisal-vs-rental-revenue-analysis/", "Appraisal versus rental revenue analysis"),
    "fallback": ("/underwriting/downside-scenario/", "Underwriting a downside scenario"),
    "platform": ("/field-guides/unlisting-future-reservations/", "Platform calendar and future reservations handoff"),
    "condo": ("/blog/mandatory-rental-pool-before-buying-str-condo/", "Mandatory condo rental-pool review"),
}

# Each entry is the question, direct answer, transaction checks, and source keys.
GENERAL = """
How do I check if short-term rentals are allowed at an address?
Start with the parcel rather than the postal address. Confirm which planning office regulates the parcel, then ask that office whether the proposed rental type is eligible at that address and what other approvals it needs.
Verify parcel number, unit identifier, jurisdiction and zoning | Ask for written confirmation covering rental type and intended stay lengths | Check association and recorded restrictions independently
parcel rules hoa
How do I find out if an HOA allows Airbnb?
Read the current governing documents and all amendments, then ask the association for written confirmation for your exact unit. Look for restrictions expressed as minimum lease terms, rental caps, registration or limits on who can manage the rental.
Request the declaration, current rules and amendments | Ask about waitlists, grandfathering and pending votes | Reconcile the written response with the recorded documents
hoa title
What should I do if a vacation rental permit is waitlisted?
Ask for your actual position and how permits are allocated, then decide whether to extend diligence or price the purchase as a property without near-term nightly rental income.
Obtain the waitlist process and evidence that waiting-list position is available to you | Ask counsel to review deadlines and extension language before they lapse | Model carrying costs until approval and check any permitted fallback
wait permit fallback
What does grandfathered short-term rental status mean when buying?
A property may operate under a prior rule or an exception that depends on its specific permit history. Before paying a premium, establish what events or interruptions can end that status and whether your purchase would preserve it.
Ask for the controlling provision and the original approval | Check operating continuity and renewal records | Confirm treatment of a new owner or entity directly with the issuing office
permit rules
How do I verify a seller’s short-term rental permit number?
Match the number against the issuing agency’s active records and verify the property, unit, holder, expiry and approved use. A number on a listing is a lead for the records request.
Request the full approval and renewal record | Match the permit to the tax parcel and street unit | Ask about conditions, open violations and transfer requirements
permit parcel
Can a city’s owner-occupancy requirement prevent me from buying an Airbnb?
An owner-occupancy condition can prevent your intended rental operation if your expected residence and use fail the applicable test. Ask how the program treats owners, co-owners, entities and operators with more than one dwelling.
State who will live on-site, in which unit and when | Ask whether your exact ownership and operating plan qualifies | Underwrite the property without that permit if eligibility is unresolved
rules parcel fallback
Which documents show whether a deed restricts short-term rental use?
Ask your title professional for the deed, recorded restrictions and every relevant document referenced in the title commitment. The restriction may be in a separate declaration or amendment referenced by recording number.
Read the instruments listed as title exceptions | Match lot and unit descriptions and check amendments | Ask counsel whether a restriction applies to the proposed stays
title hoa
Can a condo association change its minimum stay after I buy?
Whether and how a condo association can change a minimum lease term depends on its documents and applicable law. Review the amendment procedure and any proposed changes before assigning long-term value to today’s rental rules.
Ask for the leasing policy, declaration and amendments | Review meeting minutes and draft proposals | Ask counsel how a future amendment could affect existing owners
hoa title fallback
How do I check local occupancy limits for my vacation rental?
Ask the permitting authority which documents set the overnight and daytime limits for the specific unit. The approved bedroom count, fire and building approvals, parking and septic capacity can each affect what you can advertise.
Get the operating approval and any occupancy conditions | Compare approved bedrooms, wastewater design and parking plans | Underwrite the most restrictive confirmed guest limit
rules septic parcel
Can a guest house be licensed separately as a vacation rental?
Separate licensing depends on the local program and the legal status of the guest house. Confirm both the dwelling’s approval and whether the permit program allows it to be rented separately from the primary house.
Obtain the guest house’s final building approvals | Ask how permits are counted by parcel and unit | Compare both units’ parking, occupancy and owner-use requirements
parcel rules permit
Do I need a local manager to qualify for a vacation rental permit?
Check whether the issuing office requires a local contact, a minimum response capacity, documentation of a professional manager, or some combination. A management contract and an emergency contact can satisfy different obligations.
Read the local contact and response requirements | Confirm the manager can document their eligibility and availability | Put response hours and escalation in the contract
rules manager handoff
What happens if my purchase closes before my vacation rental permit is approved?
You own the property while approval is still unresolved. Assume no short-stay income until you have the required approvals for your operation, and confirm separately whether listings, reservations or other interim uses are allowed.
Record current application status and final approval conditions | Confirm post-closing cash reserves and loan or insurance conditions | Ask what happens to seller reservations in the meantime
wait permit bookings
Does a minimum-night rule apply to the whole property or each unit?
Identify which instrument sets the minimum stay and read what it regulates. A city rule may define the licensed rental unit, while a condo restriction may apply to each separately leased dwelling.
Identify all rules that govern each intended listing | Send the proposed whole-house and room-by-room scenarios to the issuing office or association | Model booking lengths using the strictest confirmed limit
rules hoa parcel
What should I ask a seller before buying an Airbnb?
Ask for proof of legal operations, cash actually collected, property condition and everything that will transfer. Have the seller show the evidence behind each material income and cost claim.
Reconcile monthly payouts, deposits and expense invoices | Request permit history, association rules, itemized furnishings and repairs | Separate accepted bookings from reservations the buyer can actually honor
check seller bookings
Can existing Airbnb reservations transfer to a buyer?
Treat the real estate sale and reservation handoff as separate transactions. Confirm with the platform and the current host what can continue under their booking arrangement, then document responsibility for guests, refunds and deposits.
Build a reservation-by-reservation inventory with stay dates and payouts | Confirm which listing and host must handle each reservation | Agree who communicates with guests, when, and who bears any cancellation cost
platform bookings handoff
Can I take over an Airbnb listing or keep its reviews after buying?
A deed transfer does not transfer the seller’s listing history. Obtain platform confirmation of your exact proposed host arrangement before attaching any price premium to existing reviews, ranking or upcoming reservations.
Separate property, furnishings and accounts in deal documents | Ask Airbnb which host and listing setup can continue | Model a fresh listing as the purchase downside
platform book fallback
How do I value furniture included with an Airbnb sale?
Build an itemized used-value estimate based on what is included, its condition and realistic comparable sales. Treat near-term replacements separately and verify how the lender wants personal property handled before agreeing to the offer allocation.
Record room, item, age, condition and replacement cost | Confirm seller ownership and exclusions in a signed schedule | Reconcile the allocation with closing, lender and insurance records
furnish check appraisal
How do I protect my deposit if a vacation rental permit cannot transfer?
Ask local transaction counsel to align deposit terms with an objective permit transfer or eligibility milestone before signing. Review exactly when you must give notice and which evidence will be sufficient.
Identify the official written decision you need | Set an inspection or approval deadline with notice and extension terms | Confirm escrow disposition under the actual contract if no approval arrives
permit wait check
Can I make an offer contingent on confirming short-term rental eligibility?
Ask local counsel to draft eligibility as a measurable condition if it is essential to the purchase. Include the exact operating plan, proof required, who can deliver it, and the consequence if confirmation is missing at the deadline.
Specify parcel, ownership, stay lengths and intended units | Obtain both public authority and association evidence if applicable | Calendar deadlines and deliver notice as the contract requires
permit wait hoa
How do I inspect a cabin I plan to rent on Airbnb?
Inspect for both physical condition and operating suitability. Prioritize roof and drainage, foundations or decks, heat, fire safety, road access, and water or wastewater systems for the expected guest count.
Walk the cabin after rain if practical and verify safe entry | Inspect steep roads, decking, drainage, water and wastewater capacity | Price critical repairs and verify who maintains access in winter
check septic parcel
How do I verify whether the septic system supports the advertised guest count?
Ask the permitting office for the approved septic design and compare it with the legal bedroom count, any rental occupancy approval and a specialist inspection. Use the approved capacity when underwriting the property.
Obtain the approved bedroom or capacity record and plans | Verify tank, field and maintenance with a qualified inspector | Reconcile the approved guest count with listing descriptions and revenue assumptions
septic check
How do I check whether all advertised bedrooms are permitted?
Compare the listing’s room count with approved plans and final inspections. Pay particular attention to converted garages, lofts, basements or additions, then reconcile what the nightly rental permit and insurer will count.
Request approved plans, permit history and final signoffs | Inspect egress and room use with qualified professionals | Remove disputed bedrooms from guest and revenue assumptions until cleared
parcel septic check
How do I verify who owns the furniture in a turnkey vacation rental?
Match a detailed furnishings list to receipts, leases, management records and a seller statement of ownership. Ask the closing team to document which items convey and identify any subscription or lease you must take over.
Check receipts, serial numbers and room photos | Identify leased pieces or packages and vendor-owned equipment | Reinspect against the signed inventory before closing
furnish handoff check
What should a vacation rental seller disclose about neighbor complaints?
Ask for the factual complaint record and have local counsel explain any disclosure duty. Noise calls, tickets, written warnings, association hearings and unresolved permit conditions can matter even if the seller has kept taking reservations.
Request association notices, municipal records and seller incident logs | Ask which complaints remain open or recurred | Confirm whether a change in owner would affect any open matter
noise permit hoa
How do I prorate deposits from future vacation rental bookings at closing?
Start with the contract and a stay-by-stay ledger. Reconcile money received, money still held by a platform, amounts due, and refund exposure before the settlement agent calculates any credit or holdback.
List each stay, channel and amount actually collected | Assign responsibility for performance, refunds and chargebacks | Reconcile the final settlement statement to the agreed ledger
book bookings platform
Should I keep the current property manager when I buy an Airbnb?
Retaining a manager can preserve local operating continuity if the team meets your standards and the agreement is assignable on acceptable terms. Verify fee economics, platform control and exit rights before deciding.
Check written consent requirements and inspect actual statements | Compare after-fee profit, coverage and references against alternatives | Set a handoff plan for access, listings and upcoming stays
manager handoff seller
How do I review a property management contract before buying a vacation rental?
Review assignment and termination first, then determine who controls the listing, money, guest data, staff and vendors. Compare every fee against the seller’s actual ledger and the buyer’s expected service level.
Mark consent, renewal, notice and termination provisions | Ask who owns accounts, photos, reviews and guest communications | Trace commissions, cleaning, markups, reserve holds and chargebacks through a sample statement
manager handoff seller
How do I spot inflated income in an Airbnb listing for sale?
Reconstruct at least one full operating cycle from monthly platform payouts and deposits. Separate nightly revenue from cleaning collections, taxes and fees, then remove one-time items and recalculate what the buyer can reasonably retain.
Compare monthly payout reports with bank deposits and refunds | Calculate booked nights and effective rate by month | Compare verified earnings with competing properties and buyer expenses
seller value appraisal
Should I get a separate inspection for a vacation rental’s pool or hot tub?
Get a qualified specialist when the general inspection excludes structural leaks, mechanical equipment, sanitation or safety barriers. Make sure the report covers the requirements and operating demands you expect as a rental.
Ask what the general inspection explicitly covers | Request written findings for pumps, heaters, barriers, electrical work and signs of leaks | Estimate repair and replacement costs and verify insurance conditions
pool check fallback
what is considered a short term rental
Find the definition in the rule that controls your purpose. A municipality’s operating definition, an association’s minimum rental term and a tax classification can use different thresholds or exceptions.
Identify the rule relevant to your decision | Check the consecutive-night threshold, exceptions and property category | Confirm local and association definitions separately
rules hoa
can you airbnb a condo
A condo can work as an Airbnb when both public approvals and the association allow the proposed stay lengths for your unit. Confirm cap availability, manager requirements and any rental-pool obligations before making rental income part of your offer.
Verify the unit with the issuing office | Obtain the declaration, rental policy and amendments | Check caps, stay minimums, permits and any rental-pool contract
hoa condo permit
can i airbnb my primary residence
Check local rules for whole-home stays and hosted stays while you are present. Separately confirm that your mortgage, insurance, lease or association permits the planned use.
Describe the number of rental nights and whether you’ll be home | Obtain address-specific authorization where required | Confirm the arrangement with the lender, insurer and association
rules hoa permit
how to get a short term rental permit
Start with the office responsible for the parcel and ask for its current application packet and eligibility screen. Build in time for any required supporting records and obtain the final approval before relying on paid stays.
Confirm the right program, unit and eligibility | Gather all required ownership, safety, parking and local-contact records | Verify inspections, issuance, renewal and applicable listing conditions
parcel rules permit
can you airbnb a tiny house
Confirm whether the unit is an approved dwelling, a movable unit or another use under local rules before assessing its rental eligibility. Use the specific foundation, site and utility setup when asking the authority.
Verify the legal unit category and approved placement | Check wastewater, access and building approvals | Confirm the permit category for that specific rental operation
parcel rules septic
how to value a vacation rental property
Compare similar real estate sales and test the property’s supported cash flow at your own costs. Separate furnishings and any verified transferable contracts so a seller’s operating claims do not inflate your price.
Develop recent property sale comps | Reconcile seller income and estimate buyer expenses | Calculate a maximum purchase price from conservative cash flow and required returns
appraisal seller value
how to value an airbnb business
Separate real estate, personal property and the actual operations you can acquire. Normalize trailing cash flow after market-rate labor and management, then exclude claimed value from non-transferable reviews, bookings or accounts.
Identify precisely what the buyer will own or control | Rebuild operating earnings from reconciled records | Stress-test under a new listing or management team
appraisal seller platform
""".strip()


# Property-specific evidence additions for the repeated restriction and comp questions.
PROPERTY = {
    "beachfront condo": (
        "Check the association’s leasing declaration, rental-pool terms and any building-specific guest restrictions.",
        "Match beach exposure and usable beach access, then compare the same building or buildings with similar assessments and amenity access.", "condo hoa"),
    "mountain cabin": (
        "Check the parcel’s jurisdiction, winter guest access and any septic or fire approval that limits stays.",
        "Match road grade, winter access, guest capacity and amenity mix. Separate holiday demand from shoulder-season demand.", "parcel septic"),
    "lake house": (
        "Ask how local rental approval intersects with overnight occupancy, shoreline access and any separate dock restrictions.",
        "Match deeded lake access, dock rights, waterfront frontage and seasonal water usability before comparing nightly rates.", "parcel septic"),
    "ski-in ski-out condo": (
        "Review the building’s rental minimums, any mandatory manager or rental pool, and resort rules that affect guest access.",
        "Verify actual ski-in ski-out access and lift connections. Compare winter peak and mud-season comps independently.", "hoa condo"),
    "desert casita": (
        "Verify the casita is approved as a dwelling and ask whether the program allows a separate permit for an accessory unit.",
        "Match privacy, a separate entry, dedicated parking and cooling or pool access. Separate event dates from ordinary weeks.", "parcel permit"),
    "downtown condo": (
        "Check the exact unit’s association declaration, building access requirements and any cap or stay-length restriction.",
        "Match walkability, parking, concierge or entry friction and overnight guest capacity within the same downtown micro-market.", "hoa condo"),
    "tiny home": (
        "Confirm its classification and approved placement, plus sanitation, utility connections and permitted use at the parcel.",
        "Exclude full-size houses and multi-unit operators. Match year-round utilities, privacy and the same tiny-home rental experience.", "parcel septic"),
    "glamping property": (
        "Ask whether the approvals cover the proposed lodging use and unit count, and verify access, sanitation and fire requirements.",
        "Match on-site facilities, bathroom privacy, road access and operating season. Compare individual units without treating entire sites as a single listing.", "parcel rules"),
    "duplex": (
        "Ask whether each unit needs its own approval and how owner-occupancy, entries and parking are counted when both units are rented.",
        "Compare per-unit stays with per-unit comps. Model a separately permitted whole-property configuration as a separate scenario.", "parcel permit"),
    "farmhouse": (
        "Check exact jurisdiction, dwelling and accessory-use approvals, shared access and wastewater capacity before making group stays part of the plan.",
        "Match distance from demand drivers, usable beds and baths, overnight capacity and year-round access. Exclude event venue revenue from overnight comps.", "parcel septic"),
}


def _key(question):
    return re.sub(r"[^a-z0-9]+", "", question.casefold())


def _make_answer(answer, checks, sources, root):
    references = []
    for source in dict.fromkeys(sources.split()):
        url, label = SOURCES[source]
        path = Path(root) / url.strip("/") / "index.html"
        if not path.is_file():
            raise ValueError(f"Missing closing evidence route: {url}")
        references.append(("https://www.bnbaccelerator.com" + url, label))
    return answer, checks.split(" | "), references


ANSWERS = {}
general_lines = GENERAL.splitlines()
for i in range(0, len(general_lines), 4):
    question, answer, checks, sources = general_lines[i:i + 4]
    ANSWERS[_key(question)] = answer, checks, sources

LISTING = _key("Can I take over an Airbnb listing or keep its reviews after buying?")
ANSWERS[_key("can you transfer an airbnb listing to a new owner")] = ANSWERS[LISTING]


def closing_answer(question, topic, root):
    """Return a direct answer, a checklist, and verified site references."""
    if topic not in {"Due diligence and closing", "Rules and permits"}:
        return None
    record = ANSWERS.get(_key(question))
    if record:
        return _make_answer(*record, root)
    for property_type, (restriction, comps, sources) in PROPERTY.items():
        rental_checks = f"What rental restrictions should I check before buying a {property_type} for Airbnb?"
        comp_checks = f"How do I find reliable revenue comps before buying a {property_type} as a vacation rental?"
        if _key(question) == _key(rental_checks):
            return _make_answer(
                restriction + " Confirm the exact unit and occupancy plan in writing before underwriting nightly stays.",
                "Match the parcel, unit and approved use | Confirm each allowing authority and its occupancy or operating conditions | Price a permitted fallback if any material restriction remains unresolved",
                sources + " rules", root,
            )
        if _key(question) == _key(comp_checks):
            return _make_answer(
                comps + " Ask for actual paid-night and rate evidence when available, and adjust for nights the owner blocks.",
                "Keep a written comp list with the unit features and date range | Compare monthly booked nights and rates rather than peak listings | Reconcile platform and seller payout evidence before setting the offer ceiling",
                sources + " value seller", root,
            )
    return None
