"""Address-level purchase research for the local buyer-question library."""
from pathlib import Path


# Comparison sets describe what to research, not where rentals are permitted.
# Each profile holds a pair of competing inventory segments, a demand test, and
# an operating cost or underwriting item specific to that market's comparison.
PROFILES = {
    "Orlando": ("theme-park corridor vacation homes and downtown lodging", "school-break demand and convention weekends", "pool service, resort fees and drive time to park entrances"),
    "Kissimmee": ("gated resort pool homes and smaller townhouses", "park holidays versus ordinary school weeks", "resort dues, amenity access and pool-heat costs"),
    "Destin": ("beach-access condos and detached homes near the harbor", "spring break and summer versus winter weeks", "wind deductibles, HOA assessments and the deeded beach access"),
    "Panama City Beach": ("Gulf-front towers and low-rise properties inland", "spring-break and school-summer demand", "condo reserves, parking passes and elevator outages"),
    "Miami": ("condo units and detached homes in distinct municipalities", "conventions, cruise weekends and longer winter stays", "building rental restrictions, flood coverage and association assessments"),
    "Fort Lauderdale": ("beach apartments and canal-area single-family homes", "cruise-related nights and winter stays versus rainy-season weeks", "flood deductibles, dock maintenance and guest parking"),
    "Tampa": ("event-adjacent houses and lower-cost residential units", "event weekends versus ordinary workweeks", "parking, flood exposure and travel time to guest destinations"),
    "St. Augustine": ("historic-core homes and beach-area homes", "holiday-lighting dates, summer beach weeks and ordinary weekdays", "historic-district approval, salt exposure and off-street parking"),
    "Key West": ("walkable Old Town units and less central island homes", "winter weeks, holiday periods and summer weekdays", "permitted rental term, wind coverage and evacuation interruptions"),
    "Fort Myers Beach": ("waterfront condos and inland houses with beach access", "winter demand and summer stays, using comparable properties that actually operated", "storm-related repair history, deductibles and current building assessments"),
    "Gatlinburg": ("mountain-view cabins and walkable downtown units", "summer and fall foliage versus midweek shoulder nights", "grades on access roads, winter access and hot-tub maintenance"),
    "Pigeon Forge": ("park-access cabins and large houses with group amenities", "school breaks and holiday events versus ordinary weekdays", "cabin parking capacity, cleaning labor and hot-tub service"),
    "Sevierville": ("higher-elevation cabins and lower-elevation homes closer to services", "fall foliage and summer gatherings versus off-season weekdays", "driveway grades, septic capacity and vendor travel charges"),
    "Nashville": ("entertainment-district condos and homes farther from downtown", "concert or stadium weekends versus non-event weeks", "group parking, local contact coverage and building rental limits"),
    "Scottsdale": ("resort-area condos and detached houses with pools", "winter golf and spring event weeks versus summer weekdays", "pool care, HVAC replacement reserves and guest parking"),
    "Sedona": ("trail-access homes and properties closer to shops and restaurants", "spring and fall hiking demand versus extreme-heat weeks", "driveway access, red-rock trailhead travel time and outdoor maintenance"),
    "Flagstaff": ("in-town houses and cabin inventory near mountain access", "snow-season weekends and summer travel versus ordinary weeks", "snow clearing, freeze protection and guest parking"),
    "Phoenix": ("pools in inland residential areas and event-adjacent condos", "winter visitor demand and event dates versus extreme-heat months", "summer cooling, pool operation and municipal boundary"),
    "Joshua Tree": ("park-gateway properties and remote desert parcels", "spring weekends and cool-weather holidays versus extreme-heat periods", "unpaved access, septic records, water source and cooling"),
    "Palm Springs": ("pool houses and condo communities", "festival and winter weeks versus summer", "pool heating and cooling, HOA stay rules and city permit eligibility"),
    "Big Bear Lake": ("lake-access cabins and homes oriented to the slopes", "ski weekends and summer lake demand versus shoulder midweeks", "snow removal, road access and winter water protection"),
    "San Diego": ("coastal units and neighborhoods serving different guest trips", "summer beach demand and convention dates versus ordinary weeks", "parking, HOA restrictions and coastal insurance quotes"),
    "South Lake Tahoe": ("beach-oriented homes and homes near ski access", "summer lake weeks and ski-season weekends versus spring shoulder", "snow removal, winter access and available insurance"),
    "Las Vegas": ("detached metro-area homes and condo-hotel inventory", "conventions and major events versus non-event dates", "licensing jurisdiction, parking and deed or hotel-program restrictions"),
    "Broken Bow": ("lake-area cabins and cabins farther from attractions", "lake-season weekends and holidays versus off-season weekdays", "gravel-road access, septic capacity and hot-tub service"),
    "Gulf Shores": ("Gulf-front condos and detached homes with beach access", "school summer, shoulder weeks and winter monthly stays", "wind deductibles, building assessments and beach-access rights"),
    "Orange Beach": ("Gulf-front towers and marina- or bay-oriented units", "school-summer dates and boating weekends versus winter", "association reserves, wind deductibles and written boat or parking access"),
    "Savannah": ("historic-district units and properties oriented to other guest trips", "festival and spring weekends versus summer weekdays", "historic-property maintenance, off-street parking and jurisdiction"),
    "Blue Ridge": ("view cabins and town-access single-family homes", "fall weekends and summer mountain trips versus shoulder weekdays", "private roads, septic capacity and drive times to services"),
    "Charleston": ("historic-city units and properties around separate beach jurisdictions", "spring weekends, weddings and summer beach weeks", "flood exposure, parking and municipality-specific approval"),
    "Myrtle Beach": ("oceanfront condos and properties near golf or family attractions", "school summer, golf shoulder seasons and winter stays", "building assessments, hurricane deductibles and guest amenity passes"),
    "Hilton Head Island": ("resort-community villas and detached homes with access to the beach", "school breaks and golf shoulder periods versus winter", "association assessments, amenity access and storm deductibles"),
    "Asheville": ("in-town properties and cabin inventory in surrounding communities", "fall foliage, summer weekends and ordinary winter weeks", "road restoration or access history, flood mapping and approval jurisdiction"),
    "Boone": ("in-town houses and high-elevation cabins outside town", "college event dates, autumn weekends and nearby winter travel demand", "driveway grades, heating and septic capacity"),
    "Outer Banks": ("ocean-side rentals and sound-side homes", "summer changeover weeks, spring or fall shoulders and storm disruption", "wind deductibles, flood exposure, access and owner-blocked weeks"),
    "Wilmington": ("in-town homes and beach properties governed by separate municipalities", "beach season and event weekends versus ordinary working weeks", "flood coverage, driveway capacity and access to the guest destination"),
    "Austin": ("event-oriented central units and quieter residential homes", "festival, football and convention dates versus ordinary weekdays", "event-dependent income, parking and city jurisdiction"),
    "Galveston": ("beach houses and historic in-town properties", "school summer and holiday weekends versus winter weekdays", "windstorm and flood deductibles, corrosion and inspection records"),
    "Fredericksburg": ("walkable cottages and acreage properties in surrounding areas", "wine-country weekends and festivals versus midweek bookings", "septic approvals, private driveways and local service coverage"),
    "San Antonio": ("visitor-core units and family houses serving separate trip purposes", "conventions and school breaks versus ordinary weekdays", "guest parking, summer HVAC and address-level eligibility"),
    "Breckenridge": ("lift-access condos and detached homes requiring transport", "ski holidays, ordinary ski weeks and summer weekends", "snow removal, HOA budget and actual lift access"),
    "Estes Park": ("park-gateway cabins and homes closer to town services", "park-season weekends and fall weeks versus winter", "wildfire insurability, cold-weather maintenance and access"),
    "Park City": ("ski-access condos and townhouses farther from lifts", "ski holidays and summer events versus shoulder weeks", "HOA rental rules, assessments and winter vendor availability"),
    "Branson": ("lake-oriented houses and condos serving entertainment trips", "summer lake weeks and holiday shows versus quieter periods", "HOA rules, amenity costs and lake or attraction access"),
    "Poconos": ("community lake homes and houses closer to ski or waterpark attractions", "summer lake stays and ski weekends versus midweek shoulder demand", "township authority, community rules, septic and winter access"),
    "Wisconsin Dells": ("resort condos and detached homes close to family attractions", "waterpark school breaks and summer holidays versus midweek shoulder", "resort dues, amenity eligibility and owner-use restrictions"),
    "Hocking Hills": ("isolated cabin parcels and homes near park entrances", "fall hiking and summer weekends versus winter midweeks", "driveway access, private wells, septic and vendor travel"),
    "Finger Lakes": ("lakefront homes and inland properties serving wineries or fall travel", "waterfront summer weeks and harvest season versus winter", "dock rights, septic capacity and seasonal access"),
}

STATE_SLUGS = {
    "AL": "alabama", "AZ": "arizona", "CA": "california", "CO": "colorado",
    "FL": "florida", "GA": "georgia", "MO": "missouri", "NC": "north-carolina",
    "NV": "nevada", "NY": "new-york", "OK": "oklahoma", "PA": "pennsylvania",
    "SC": "south-carolina", "TN": "tennessee", "TX": "texas", "UT": "utah",
}
MARKET_SLUGS = {
    "Big Bear Lake": "big-bear", "Phoenix": "phoenix-mesa", "South Lake Tahoe": "lake-tahoe",
}
CENSUS = (
    "https://geocoding.geo.census.gov/geocoder/geographies/address",
    "U.S. Census Geocoder for initial jurisdiction screening",
)
FLOOD = ("https://msc.fema.gov/portal/home", "FEMA Flood Map Service Center")
LOAN = (
    "https://www.consumerfinance.gov/owning-a-home/compare/compare-loan-estimates/",
    "CFPB guide to comparing Loan Estimates",
)


# Match the question itself because several distinct questions share a topic.
def market_answer(question, market, topic, root):
    city, _, state = market.rpartition(", ")
    if not city:
        city = market
    inventory, demand, risk = PROFILES.get(
        city,
        (
            "the main competing property types in the search area",
            "peak weekends and ordinary shoulder-season weekdays",
            "property-level repairs, insurability and service availability",
        ),
    )
    q = question.lower()
    if "where can i find short-term rentals for sale" in q:
        answer = (
            f"Ask a local buyer's agent for an address-level search in {city} and compare {inventory} as separate groups. "
            "Use an MLS map to get the parcel and building name, then ask for the seller's operating records and written use eligibility before prioritizing a showing. "
            "An active hosting listing is a useful lead. Match it to the sale address and confirm that a buyer can legally continue the use."
        )
        checks = [
            "Ask for parcel IDs, HOA or building names and written permit status with each listing.",
            "Track recorded sale prices, days on market and seller concessions separately from advertised prices.",
            "Keep an eligibility column for each property so unverified listings cannot inflate the shortlist.",
        ]
        links = [("/buy-a-short-term-rental/", "Short-term rental purchase guide"),
                 ("/guides/str-search-property-match-questions/", "Property search and matching questions")]
    elif "good investment" in q:
        answer = (
            f"A {city} Airbnb is a candidate if the exact address is eligible and cash flow survives a weak season. "
            f"Compare {inventory} on annual cash flow after debt, including {risk}. "
            "Set a maximum offer using a lower revenue case and a realistic allowance for startup cash. If those assumptions push the return below your target, lower the price or move on."
        )
        checks = [
            f"Model both {demand}, then test a weaker booking calendar.",
            "Include closing, furnishing, repairs, reserves and debt when calculating cash invested.",
            "Set a separate fallback value for a different legal use if short-term operation cannot continue.",
        ]
        links = [("/tools/str-downside-calculator/", "Short-term rental downside calculator"),
                 ("/underwriting/cash-needed-to-buy/", "Cash needed to buy")]
    elif "best areas" in q:
        answer = (
            f"Shortlist {inventory} in {city} by guest trip purpose. "
            "Map candidate addresses against the destinations each listing would serve and check actual door-to-destination travel times during busy periods. "
            f"Evaluate {demand} for each area. A neighborhood moves up the shortlist only when eligible inventory and weak-month economics fit the same buy box."
        )
        checks = [
            "Set a maximum drive or walk time for the main guest use case and test it from several candidate addresses.",
            "Rank neighborhood groups by comparable net revenue, upfront cash and permitted guest capacity.",
            f"Estimate the full cost of {risk} for competing property types.",
        ]
        links = [("/guides/str-market-analysis-report/", "Market analysis report guide"),
                 ("/underwriting/hoa-restrictions/", "HOA restrictions diligence")]
    elif "new short-term rental permit" in q:
        answer = (
            f"Whether a new permit is available in {city} depends on who governs the exact parcel and which permit category the proposed rental falls into. "
            "Ask the local planning or licensing office in writing whether it will accept a new application for that address and ownership structure, whether capacity is capped, and whether inspections or approvals come first."
        )
        checks = [
            "Give the office the parcel ID, unit number, intended owner-use and proposed stay length.",
            "Ask whether any cap, waitlist, zoning, owner-occupancy requirement or prior violation affects that application.",
            "Build a permit lead time and a no-rental scenario into the acquisition budget.",
        ]
        links = [CENSUS, ("/regulations/", "Short-term rental regulations guide")]
    elif city == "Savannah" and "permit transfer" in q:
        answer = (
            "The City of Savannah says its short-term vacation rental certificates do not transfer to a buyer. "
            "For a parcel with a qualifying pre-existing certificate, a limited ward-cap exception may apply to "
            "the buyer's own new application if it is filed within six months of the title transfer. "
            "Confirm that path for the exact parcel with the City before relying on continued rental income."
        )
        checks = [
            "Request the seller's certificate, original issue date, renewal record and exact parcel and unit.",
            "Ask the City whether the certificate qualifies for the cap exception and confirm your filing and operating requirements.",
            "Plan and fund the period between closing and issuance of a new certificate.",
        ]
        links = [
            ("https://www.savannahga.gov/2327/STVR-Regulations", "City of Savannah STVR regulations"),
            ("https://www.savannahga.gov/3945/STVR-Application-Process", "City of Savannah STVR application process"),
            ("/underwriting/permit-transfer/", "Permit transfer diligence"),
        ]
    elif "permit transfer" in q:
        answer = (
            f"Treat the seller's permit for a {city} property as evidence of the seller's operation. "
            "Ask the issuer whether the buyer can transfer it, must reapply before or after closing, or loses an existing exception at the ownership change. "
            "Have closing counsel review the written answer and decide whether to make use eligibility a contract condition."
        )
        checks = [
            "Collect the permit, expiration date, named licensee and recipient's intended ownership entity.",
            "Ask the office what happens at deed transfer and whether existing bookings can continue during any application gap.",
            "Remove business or permit value from the offer if continuation cannot be confirmed.",
        ]
        links = [("/underwriting/permit-transfer/", "Permit transfer diligence"),
                 ("/regulations/", "Short-term rental regulations guide")]
    elif "specific address" in q:
        answer = (
            f"Match the {city} mailing address to the parcel and unit in local assessor or GIS records. "
            "Use the city or county planning office to verify jurisdiction, zoning, overlays and the proposed use at that parcel. "
            "Review separately recorded covenants and complex rules because a local approval may still leave property-level limits."
        )
        checks = [
            "Save the parcel record and local zoning map layer with the retrieval date.",
            "Ask planning staff for a written parcel-specific decision covering whole-home versus room rentals and the planned rental term.",
            "Obtain the current association declaration and amendments independently of the seller's listing description.",
        ]
        links = [CENSUS, ("/underwriting/hoa-restrictions/", "HOA restrictions diligence")]
    elif "typical airbnb make" in q:
        answer = (
            f"Estimate income for a {city} Airbnb by matching the subject to {inventory} and using the segment that actually competes for the same guests. "
            f"Build monthly room revenue from booked nights and realized nightly rate, with separate cases for {demand}. "
            "Reconcile cash receipts with the gross figures before subtracting expenses to estimate owner cash flow."
        )
        checks = [
            "Obtain at least one full year of seller statements or private comparable records when available.",
            "Reconcile refunded stays, lodging taxes, platform fees and cleaning charges between gross bookings and deposits.",
            f"Budget {risk} separately from mortgage costs and owner distributions.",
        ]
        links = [("/data/average-str-revenue-by-market/", "Market revenue benchmarks"),
                 ("/tools/str-revenue-calculator/", "Short-term rental revenue calculator")]
    elif "how seasonal" in q:
        answer = (
            f"Test the seasonality of a {city} rental by comparing {demand} using monthly revenue, paid nights and nightly rate. "
            "Distinguish the calendar effect from owner blocks, maintenance downtime and changes in management. "
            "Stress-test a weak month and a peak disruption instead of distributing annual sales evenly across the year."
        )
        checks = [
            "Chart two full calendar years of comparable booked nights, rates and revenue where supported.",
            "Mark dates when the property was unavailable and compare weekday and weekend performance separately.",
            "Calculate the cash reserve needed to cover the largest consecutive low-season operating shortfall.",
        ]
        links = [("/tools/str-downside-calculator/", "Short-term rental downside calculator"),
                 ("/data/str-occupancy-rates-2026/", "Market occupancy benchmark guide")]
    elif "turnkey vacation rental" in q:
        answer = (
            f"Ask brokers familiar with {inventory} for {city} listings whose sellers can provide a complete operating file. "
            "Request monthly channel exports, manager statements, deposits, inventory and future bookings. "
            "Verify which agreements, assets and authorizations can carry forward when ownership changes before paying a premium for an operating property."
        )
        checks = [
            "Reconcile the trailing 12 months of channel reports and deposits, including refunds and payouts.",
            "Identify what is included in the sale, from furnishings and equipment to operating contracts and marketing assets.",
            "Price a relaunch separately if the listing, reviews, future bookings or operating authority cannot continue.",
        ]
        links = [("/underwriting/seller-financials/", "Seller financial diligence"),
                 ("/guides/bnb-turnkey-management-handoff/", "Turnkey management handoff")]
    elif "too many airbnb listings" in q:
        answer = (
            f"Measure competitive supply in {city} within the same bedroom count, capacity and trip purpose. "
            f"Separate {inventory} before comparing listings. Track new supply, realized rates and paid nights on ordinary weeks to see if available nights are increasing faster than bookings. "
            "Treat a single public calendar snapshot as a lead because closed nights can also come from owner blocks or other restrictions."
        )
        checks = [
            "Use consistent map boundaries and filter out host duplicate listings and incomparable properties.",
            f"Check the same season and day of week across multiple observations, covering {demand}.",
            "Model what happens if you match an established listing's lower realized rate for the first several months.",
        ]
        links = [("/guides/str-market-analysis-report/", "Market analysis report guide"),
                 ("/tools/str-downside-calculator/", "Short-term rental downside calculator")]
    elif "finance a short-term rental purchase" in q:
        answer = (
            f"Get written loan scenarios for the exact {city} property and tell lenders how you intend to use it. "
            "Compare full-documentation investment loans and rental-income-based products where available, using the same price, closing date and cash reserves. "
            f"Check whether the lender's property criteria affect your search for {inventory} and confirm which income evidence the lender will accept."
        )
        checks = [
            "Ask about down payment, points, cash reserves, escrow, prepayment terms and what happens if the projected rent is reduced.",
            "Verify eligibility for the title entity, association and proposed rental use.",
            f"Run cash flow with the actual payment and a separate line item for {risk}.",
        ]
        links = [LOAN, ("/financing/conventional-vs-dscr/", "Conventional versus DSCR financing")]
    elif "budget for short-term rental insurance" in q:
        answer = (
            f"Budget short-term rental insurance in {city} using written quotes for the exact address and intended hospitality use. "
            f"Tell brokers about relevant features and exposures such as {risk}. "
            "Compare covered perils, deductibles, liability, exclusions and any loss-of-income terms. Test the largest plausible deductible against the cash you expect to retain after closing."
        )
        checks = [
            "Give brokers the advertised occupancy, property type, roof age, amenities and hosting schedule.",
            "Where appropriate, price flood, wind or wildfire coverage and check what any association master policy excludes.",
            "Ask for the binder conditions, quote expiration and proof the lender accepts the coverage.",
        ]
        links = [FLOOD, ("/underwriting/insurance-quote/", "Insurance quote diligence")]
    elif "management fees" in q and city == "Pigeon Forge":
        answer = (
            "Fairly and Avada each publish a 20% fee in their Pigeon Forge materials. "
            "Compare the fee base, local service costs and payout using the same cabin and bookings."
        )
        checks = [
            "Calculate the fee on a written example including channel costs and excluded receipts.",
            "Identify who handles local visits, linen and amenity work and what they bill separately.",
            "Request a sample owner statement, repair approval rules and the exit and transition terms.",
        ]
        links = [("/guides/str-property-management-sop/", "Property management responsibilities"),
                 ("/guides/bnb-turnkey-management-handoff/", "Turnkey management handoff")]
    elif "management fees" in q:
        answer = (
            f"Compare {city} vacation rental management costs by asking local operators to quote the same representative property and scope. "
            "Calculate what each agreement costs in a high- and low-revenue month, including how cleaning, channel fees, maintenance markups and owner-use stays are billed. "
            f"Make sure the quote covers work related to {risk} where relevant."
        )
        checks = [
            "Confirm which revenue base the percentage applies to, and whether minimum or onboarding fees apply.",
            "Separate pass-through expenses from markups and ask who approves larger charges.",
            "Request a sample owner statement and review cancellation notice, transition fees and control of the listings.",
        ]
        links = [("/guides/str-property-management-sop/", "Property management responsibilities"),
                 ("/guides/bnb-turnkey-management-handoff/", "Turnkey management handoff")]
    elif "minimum-night" in q:
        answer = (
            f"Check stay length rules for the exact {city} address, permit type and building. "
            "Ask the issuer how it defines short stays and whether different terms apply by zone or permit category. "
            f"Confirm the association's written rule independently, then rerun the calendar for {demand} under the strictest applicable rule."
        )
        checks = [
            "Get the municipal ordinance and any current association declaration, amendment or rental policy.",
            "Ask what the stated minimum applies to, and whether owner occupancy or a different permit category changes it.",
            "Estimate the longer-stay calendar using actual comparable bookings and turnover costs.",
        ]
        links = [("/regulations/", "Short-term rental regulations guide"),
                 ("/tools/stay-length-turnover-cost/", "Stay-length turnover cost calculator")]
    elif "comparable airbnb listings" in q:
        answer = (
            f"Build the {city} comparable set around {inventory}, then keep only the segment and guest use case that match the subject. "
            "Compare capacity, usable bedrooms, amenity access, review history, parking and guest travel time. "
            "Use booked-night and realized-rate evidence when it is available and record differences that would materially affect a buyer's projection."
        )
        checks = [
            "Use a small matched set before expanding the map or widening the guest capacity.",
            f"Compare the same dates for {demand} and exclude non-replicable event spikes from the base case.",
            "Pair public listing evidence with the seller's operating statements and label which inputs are estimates.",
        ]
        links = [("/guides/str-deal-evidence-register/", "Deal evidence register"),
                 ("/underwriting/seller-financials/", "Seller financial diligence")]
    elif "occupancy rate" in q:
        answer = (
            f"Set {city} occupancy month by month from properties that share the target's guest capacity and location. "
            f"Model {demand} separately, with a lease-up or relaunch adjustment and a downside case. "
            "Measure paid booked nights against available nights and keep a second measure against total calendar nights to show the effect of owner or maintenance blocks."
        )
        checks = [
            "Separate paid nights from blocked nights when comparing seller records and market reports.",
            "Calculate revenue as booked nights times realized nightly rate for each month.",
            "Calculate break-even occupancy after adding debt and operating costs, then test whether the downside remains fundable.",
        ]
        links = [("/underwriting/break-even-occupancy/", "Break-even occupancy guide"),
                 ("/data/str-occupancy-rates-2026/", "Market occupancy benchmark guide")]
    else:
        answer = (
            f"For a purchase in {city}, compare {inventory} and identify the exact parcel before applying any market assumption. "
            f"Verify written permission and build property-specific cost and cash-flow scenarios that include {risk}. "
            f"Use evidence from {demand} instead of assuming every month behaves the same."
        )
        checks = [
            "Record the parcel, governing authority, property type and operating model.",
            "Confirm the property's permitted use and get primary documents for the assumptions that drive the offer.",
            "Set a deadline for evidence that could change the purchase price or decision.",
        ]
        links = [("/guides/str-deal-evidence-register/", "Deal evidence register"),
                 ("/buy-a-short-term-rental/", "Short-term rental purchase guide")]

    root = Path(root)
    market_slug = MARKET_SLUGS.get(city, city.lower().replace(" ", "-"))
    supplemental = []
    state_slug = STATE_SLUGS.get(state)
    if topic == "Rules and permits" and state_slug:
        supplemental.append((f"/regulations/{state_slug}/", f"{state} regulations overview"))
    supplemental.append((f"/markets/{market_slug}/", f"{city} market guide"))
    links.extend(
        (url, label)
        for url, label in supplemental
        if (root / url.strip("/") / "index.html").is_file()
    )
    return answer, checks, links
