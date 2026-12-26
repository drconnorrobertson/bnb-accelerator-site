// Keep public evidence wording consistent when older generators are rerun.
export function normalizePerformanceDisclosures(html, path) {
  let output = html.replaceAll(
    'Client results shown are actual outcomes for specific properties and are not typical or promised.',
    'Published examples may include recorded tracker figures, client reports, forecasts and tax illustrations. They are not independently verified typical returns; check the source, period, expenses and investment denominator on each example.'
  ).replaceAll(
    '<strong>4.5/5</strong> on Trustpilot',
    '<a href="/reviews/client-experience-and-review-sources/">Review sources and dates</a>'
  );
  // The old shared Organization description embeds a superseded client count.
  // Replace that exact description without changing article text or dated records.
  output = output.replaceAll("BNB Accelerator is a done-for-you short-term rental acquisition firm that finds, underwrites, negotiates and closes cash-flowing Airbnb investment properties on behalf of high-income earners. Founded in 2021, it has closed more than 500 homes for over 260 clients across roughly 20 US markets.", "BNB Accelerator coordinates short-term rental sourcing, property evaluation, purchase and launch planning for buyers, including high-income professionals. The written engagement defines service scope. Buyers retain approval decisions and separately retain qualified professionals where required.");
  // /reviews/ is the source directory. Preserve links to it: rewriting them
  // to the evidence overview made its 'Browse the directory' link point to itself.
  if (/^case-studies\/.+\/index\.html$/.test(path)) {
    output = output.replace(
      /\$[\d,]+ a year in cash flow on \$[\d,]+ of cash invested, a [\d.]+% cash-on-cash return\./g,
      'The tracker records annual cash flow and a cash-on-cash percentage; confirm the reporting period, expense coverage and denominator before relying on those fields.'
    );
  }
  // Reconcile the shared footer without changing the review-source directory.
  output = output.replaceAll('<strong>260+</strong> clients', '<strong>300+</strong> clients (company-reported)');
  return output;
}
