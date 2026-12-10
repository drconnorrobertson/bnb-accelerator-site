"""Editorial content for the lodging tax reconciliation buyer guide."""

LODGING_TAX_RECONCILIATION = {'lead': 'Reconcile lodging taxes by property, booking channel, jurisdiction and filing period. Match charges and '
         'payouts to the amount each party actually remits, then document who owns remaining registrations, '
         'returns and payments after closing.',
 'description': 'Reconcile platform, manager and direct-booking lodging taxes with a worked acquisition ledger, '
                'tax remittance evidence and first-month handoff.',
 'sections': [('Map the address and each reporting account',
               ['Start with the exact rental address, unit, operating entity and date on which the buyer or its '
                'manager will take responsibility. Use those details to identify which state and local offices '
                'administer taxes on the accommodation. A mailing address can cross municipal boundaries, and a '
                'platform may display several tax lines on the same receipt. Record the official rate guidance '
                'and its effective dates, the applicable taxable charges and exemptions, the collection party, '
                'the filing party and the evidence needed for each tax. Keep the original instructions with the '
                'worksheet version, so another reviewer can reproduce the analysis later.',
                'Do this separately for marketplace reservations, manager-originated reservations and '
                'owner-originated bookings. For an existing property, ask the seller for one recent completed '
                'reporting period with a booking export, platform tax reports, management statement, payment '
                'processor activity, and filing and payment acknowledgments. Use a period that includes more than '
                'one channel so you can see where the same property is treated differently. Ask who will give the '
                'buyer access to records after closing and which records the seller or outgoing manager keeps. '
                'Handle any guest information in those exports with appropriate limits on sharing and retention.',
                'On the buyer’s version of the worksheet, give each tax a row for each channel. If the '
                'marketplace collects and remits one tax, save the statement for that tax and period and check '
                'whether there is a separate filing or reporting entry for the operator. For a tax collected by '
                'the manager, request proof that the agreement and local registration support its proposed role '
                'and identify the account on which the manager reports. An owner’s direct booking might have all '
                'responsibilities on the owner’s side. Separate the authority’s requirements from contractual '
                'responsibilities in the management agreement, then look for a mismatch between the two.']),
              ('Check what the jurisdiction and channel actually cover',
               ['Florida’s Department of Revenue explains that the state sales tax and applicable discretionary '
                'surtax on transient accommodations are reported separately from county-administered local option '
                'taxes in counties where local administration applies. As an example, the Okaloosa County Clerk '
                'publishes a notice that the county does not contract with the listed booking platforms to '
                'receive county tourist development tax on an owner’s behalf. Use the clerk’s instructions to '
                'verify the county account, filing period and the party responsible at the acquired address. '
                'Check the separate Florida requirements rather than inferring state treatment from a county '
                'notice. <a href="https://floridarevenue.com/Forms_library/current/brochure/gt800034.pdf">Florida '
                'Department of Revenue transient accommodation guidance</a> and <a '
                'href="https://okaloosaclerk.com/board-services/tourist-development-tax/">Okaloosa County tourist '
                'development tax guidance</a>',
                'Colorado’s Department of Revenue describes marketplace facilitators collecting and remitting '
                'applicable state and state-administered sales taxes, county lodging taxes and local marketing '
                'district taxes in its rooms and accommodations guidance. The same guidance explicitly excludes '
                'sales taxes administered by home-rule cities from its scope. If a property is in one of those '
                'cities, verify what that city requires and obtain written channel-specific evidence before '
                'marking a tax as handled. Separate a local tax that is state-administered from a similarly named '
                'tax that has its own local return. <a '
                'href="https://tax.colorado.gov/sales-use-tax-topics-rooms-accommodations">Colorado rooms and '
                'accommodations guidance</a>',
                'Washington’s Department of Revenue discusses online marketplaces and property managers '
                'separately and explains that hosts may still have to register or report rental receipts when '
                'those parties collect taxes. Its guide describes reporting and deductions for certain '
                'facilitated sales. Use the instructions applicable to the operator’s account instead of netting '
                'marketplace receipts to zero or copying another host’s filing method. In any location, preserve '
                'the dated official direction for the exact tax and ask which party reports or files when the '
                'channel collects and remits. <a href="https://dor.wa.gov/book/export/html/911">Washington '
                'Department of Revenue guidance for marketplaces and property managers</a>']),
              ('Build a transaction register that explains the deposits',
               ['At the transaction level, record a reservation ID, source channel, booking and stay dates, '
                'location or unit, lodging charges, fees, discounts, cancellations, refunds, and each tax as a '
                'separate amount. Keep a field for what the guest paid and a separate field for what was sent to '
                'the owner or manager. Store the processor fee, management fee, adjustment and platform report '
                'reference beside the related booking. Tag pending deposits and cross-period adjustments so the '
                'bank reconciliation can show timing differences without hiding them inside a revenue line.',
                'Use the jurisdiction’s written directions to determine which reporting period a stay, prepayment '
                'or refund belongs in. Record the source documents and posting dates. If the booking takes place '
                'in one period, the stay takes place in another, and the cash arrives in a third, keep all three '
                'dates. That allows the bookkeeper to prepare a bank reconciliation and a tax worksheet from the '
                'same data while applying their respective rules. Ask which evidence is required for any claimed '
                'exemption, and save the qualifying documentation with the period rather than accepting a booking '
                'note as proof.',
                'Have the manager show the difference between a tax labeled “collected” and its payment '
                'destination. A guest receipt shows what the guest was charged. A facilitator remittance export, '
                'account statement or filing confirmation can show what the responsible party reported or paid on '
                'particular transactions. Pin the original report to the ledger and note any difference. When a '
                'field says “taxes,” ask for the jurisdiction breakdown. If the platform does not provide it, '
                'request written clarification and put the row in the unresolved column until you can support '
                'it.']),
              ('Work a month across three booking channels',
               ['The following rates, fees and tax assignments are invented to show the reconciliation. Assume '
                'there are two taxes in the example, Tax A at 7 percent and Tax B at 4 percent, and the pre-tax '
                'lodging amount shown is the entire taxable base. A real authority may treat additional fees, '
                'discounts and refunds differently. Assume there are no payment delays or refunds in this first '
                'version, and amounts withheld by a channel are credited in the tax file only when supported by '
                'its report.',
                'Marketplace lodging is $6,000. The platform charges the guest $420 for Tax A and $240 for Tax B, '
                'making guest charges $6,660. It remits the $420 Tax A amount and passes $240 Tax B to the owner '
                'to remit. After a $180 host service fee, net owner cash from the marketplace is $6,060: $6,000 '
                'plus $240 less $180. In the ledger the rent is $6,000, the host service fee is $180, and $240 of '
                'the cash received is marked for Tax B. The marketplace’s $420 remittance is evidenced by its '
                'report and did not enter the operating bank account.',
                'Manager-originated lodging is $2,500. The guest pays $2,775, including $175 in Tax A and $100 in '
                'Tax B. The manager collects both, remits $175 of Tax A under the verified accounting arrangement '
                'assumed for this example, and pays the $100 Tax B to the owner alongside the net lodging. '
                'Assuming a $500 management fee, the owner receives $2,100: $2,500 plus $100 less $500. Request '
                'the management statement with that structure itemized and written evidence connecting the $175 '
                'payment to the correct tax and period.',
                'Owner-direct lodging is $1,500. The owner’s processor charges the guest $1,665, including $105 '
                'Tax A and $60 Tax B. The processor takes a hypothetical $45 fee and pays the owner $1,620. The '
                'owner still holds $165 for the two authorities under the example arrangement. A processor '
                'statement shows receipts and fees, while the registration, return and payment acknowledgments '
                'establish how the owner reported and remitted. Do not assign collection or filing responsibility '
                'to the processor merely because the processor handled the payment.',
                'Across the channels, lodging booked is $10,000, guest tax charged is $1,100 and guest charges '
                'total $11,100. The platform and manager remit $595 directly, leaving $505 of tax cash with the '
                'owner: $105 for Tax A and $400 for Tax B. Combined fees are $725 and combined owner deposits are '
                '$9,780. Paying the $505 leaves $9,275 in cash before other expenses. That equals the $10,000 '
                'lodging less the $725 in fees. Keep the gross guest charge figure visible as a cross-check and '
                'report property revenue using a consistent pre-tax lodging line for the underwriting comparison.',
                'Add a $300 direct-booking refund to stress the file. Suppose the original two taxes were charged '
                'on that lodging, the hypothetical authority permits the adjustment for the illustrated period '
                'and the processor fee is unchanged. The guest receives $333: $300 lodging plus $21 Tax A and $12 '
                'Tax B. The operating deposit total falls from $9,780 to $9,447 and the owner tax amount falls '
                'from $505 to $472. Cash after that remittance is $8,975, matching $9,700 adjusted lodging less '
                '$725 in fees. If the refund and tax adjustment belong to different periods under the real '
                'instructions, track them in separate period rows and carry the bridge item forward.']),
              ('Tie the calculation to a purchase and closing decision',
               ['Ask the seller or manager for a list of open tax periods, refunds that remain pending and '
                'reservations that straddle the transfer. Maintain a dated reservation list showing money already '
                'collected, who holds it and what amounts are planned to change hands. Reconcile the numbers to a '
                'proposed settlement or handoff schedule. If the seller’s last return uses an old account or one '
                'management account covers several properties, ask for a defensible unit-level reconciliation and '
                'avoid assuming that credentials or registrations transfer. Have the agency, settlement team and '
                'adviser confirm who reports pre-closing stays and which account covers post-closing collection.',
                'For example, assume the purchase file shows a $505 balance for owner-held taxes from the example '
                'month and only $300 set aside for it. Flag the $205 cash gap separately from lodging receipts '
                'and ask which party is responsible and how the settlement should reflect it. If another report '
                'shows $100 that the manager had already remitted against the same balance, require the authority '
                'and period detail before reducing the gap. Have counsel and the tax adviser decide whether the '
                'issue calls for more evidence, a correction, a settlement line or another contract treatment. '
                'Keep projected operating margin separate from any potential exposure inherited or assumed at '
                'closing.',
                'Give the new operator a simple first-month acceptance test. Every channel has an example guest '
                'record and a named party for each tax, and the owner can identify where that responsibility '
                'appears in official instructions and written terms. Map settlement cash to the reservations and '
                'adjustments. Set a date to collect facilitator reports, obtain the manager’s remittance records, '
                'review the owner-ledger liability, file as required and retain receipts. If sales are zero, '
                'confirm whether the specific account still requires a return. If another person is doing the '
                'filing, identify who checks that it was accepted and what evidence is saved.',
                'Finally, include the reconciled period in the buyer’s operating file. Show separately the gross '
                'booking amount, lodging income, taxes charged, direct third-party remittance, owner tax balance, '
                'platform and management fees, and deposits. Let the next reviewer reproduce the arithmetic from '
                'the saved exports. Set a change trigger for a new channel, a change of manager, an agency rate '
                'update or a move to a different booking policy. Have the responsible person refresh the matrix '
                'and reconcile a sample booking after each change. Daily pricing and year-end income reporting '
                'have their own purposes; the lodging tax file answers who charged, held, remitted and reported '
                'each tax on the specific booking.']),
              ('Resolve discrepancies with an exception log',
               ['Keep a queue for unexplained differences. For example, the booking export may show $30 more tax '
                'collected than the amount reflected on the platform’s tax report. The booking could have changed '
                'after the platform generated the first export, a refund might still be pending, or the report '
                'might omit a tax that follows a different remittance path. Save both records and trace the '
                'reservation through the guest receipt and subsequent transaction activity. Assign the difference '
                'to the team member who can obtain the corrected statement. Set a deadline tied to the next '
                'filing and note how the amount is treated while the question is open.',
                'If the report balances in aggregate while an individual channel does not, keep looking at '
                'channel detail. One channel could be overstated by the same amount another is understated, '
                'leaving aggregate tax dollars unchanged and the filing entries assigned incorrectly. Tag manual '
                'adjustments with a reason, author, source and date. Review the register when a booking goes '
                'through a manager-owned account or a second website, because the person collecting the funds and '
                'the person appearing on the statement can differ. Bring the official instructions and records to '
                'the preparer if the appropriate treatment is still unclear.',
                'For the handoff meeting, ask the outgoing operator to show how to recreate the previous return '
                'directly from the underlying exports. Then have the incoming manager repeat the same steps with '
                'the first post-closing period using the buyer-side accounts. A matching dollar total is one '
                'check. The handoff is complete when the new operator can also explain which receipts each '
                'authority can see, which documents support amounts handled by a third party, and which payment '
                'entry reconciles to the reporting account.'])],
 'faqs': [("Does a platform's lodging tax collection cover my entire account?",
           "Check each tax and channel against the administering authority's instructions. Some taxes may be "
           'collected or remitted separately, and an operator may still have reporting responsibilities.'),
          ('How do I reconcile lodging taxes after buying a rental?',
           'Map each channel and tax, itemize guest charges and fees, separate third-party remittances, reconcile '
           "deposits and hold the buyer's supported tax balance for filing and payment.")]}
