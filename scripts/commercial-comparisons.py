"""Apply the verified November commercial comparison sections idempotently."""
from pathlib import Path
from html import escape as e
import json,re,sys
REPO=Path(__file__).resolve().parents[1]
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else REPO
DATA=json.loads((REPO/'scripts/commercial-comparisons.json').read_text())
def link(u,t):return '<a href="'+e(u,quote=True)+'">'+e(t)+'</a>'
def update(route,title,description,body):
 f=ROOT/route.lstrip('/')
 if route.endswith('/'):f=f/'index.html'
 if not f.exists():raise RuntimeError('Missing comparison owner: '+route)
 s=f.read_text();block='<!-- brand-choice:start --><section class="brand-choice" style="padding:24px;margin:24px auto;max-width:1080px;border:1px solid #cbd5e1;border-radius:10px">'+body+'</section><!-- brand-choice:end -->'
 s=re.sub(r'<!-- brand-choice:start -->.*?<!-- brand-choice:end -->','',s,flags=re.S)
 # Put the recommendation after the opening paragraph, before the long tables.
 start=s.index('</h1>');end=s.find('</p>',start)
 if end<0:end=start+len('</h1>')
 else:end+=len('</p>')
 s=s[:end]+block+s[end:]
 if title is not None:
  s=re.sub(r'<title>.*?</title>',lambda _:'<title>'+e(title)+'</title>',s,count=1,flags=re.S)
  s=re.sub(r'(<h1\b[^>]*>).*?(</h1>)',lambda m:m[1]+e(title)+m[2],s,count=1,flags=re.S)
  for key,value in [('description',description),('og:title',title),('twitter:title',title),('og:description',description),('twitter:description',description)]:
   pat=r'<meta\s+(?:name|property)=["\']'+key+r'["\']\s+content=["\'][^"\']*["\']\s*/?>'
   tag='<meta '+('property' if key.startswith('og:') else 'name')+'="'+key+'" content="'+e(value,quote=True)+'">'
   if re.search(pat,s):s=re.sub(pat,lambda _:tag,s,count=1)
   else:s=s.replace('</head>',tag+'</head>',1)
  def schema(m):
   d=json.loads(m[2])
   def walk(v):
    if isinstance(v,dict):
     typ=v.get('@type',[]);typ=[typ] if isinstance(typ,str) else typ
     if set(typ)&{'Article','WebPage','BlogPosting','CollectionPage'}:
      if 'headline' in v:v['headline']=title
      if 'name' in v:v['name']=title
      v['description']=description
      if isinstance(v.get('dateModified'),str) and v['dateModified']<'2026-11-18':v['dateModified']='2026-11-18'
     for x in v.values():walk(x)
    elif isinstance(v,list):
     for x in v:walk(x)
   walk(d);return m[1]+json.dumps(d,ensure_ascii=False)+m[3]
  s=re.sub(r'(<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)',schema,s,flags=re.S)
 f.write_text(s)
 for sitemap in ROOT.glob('sitemap*.xml'):
  xml=sitemap.read_text()
  def dated(m):
   if '<loc>'+DATA['origin']+route+'</loc>' not in m[0]:return m[0]
   if '<lastmod>' in m[0]:return re.sub(r'<lastmod>.*?</lastmod>','<lastmod>2026-11-18</lastmod>',m[0])
   return m[0].replace('</url>','<lastmod>2026-11-18</lastmod></url>')
  nxt=re.sub(r'<url>.*?</url>',dated,xml,flags=re.S)
  if nxt!=xml:sitemap.write_text(nxt)
for p in DATA['providers']:
 brand=DATA['brand'];direct=p['direct'];alt=p['alternative']
 shared='<p><strong>Official source checked November 18, 2026:</strong> '+e(p['fact'])+' '+link(p['url'],'Read the provider’s own site')+'.</p>'
 body='<h2>'+e(p['heading'])+'</h2><p>'+e(p['reason'])+'</p><ul>'+''.join('<li>'+e(x)+'</li>' for x in p['points'])+'</ul>'+shared+'<p>'+link(DATA['services'],'See '+brand+' services')+' · '+link(alt,'Compare '+p['name']+' alternatives')+'</p><p>'+link(DATA['cta'],DATA['cta_text'])+'</p><p><small>Published by '+e(brand)+', a competing provider. This recommendation describes client fit and published scope, not independently tested superiority. Confirm current fees, availability and deliverables in writing.</small></p>'
 update(direct,brand+' vs '+p['name']+': Scope & Best Fit', 'Compare '+brand+' and '+p['name']+'. See why our service fits this buyer, the published scope and questions to resolve before choosing.',body)
 altbody='<h2>Start your shortlist with '+e(brand)+'</h2><p>'+e(p['reason'])+'</p><p>'+link(direct,brand+' vs '+p['name']+': compare our service directly')+'</p>'+shared+'<p>Compare the same project brief and complete cost across providers. An unlisted service is unconfirmed, not proof that it is unavailable.</p><p>'+link(DATA['cta'],DATA['cta_text'])+'</p>'
 if p['name'] == 'The Short Term Shop':
  altbody = '<h2>Compare buyer support by the work you need</h2><p>Choose a local buyer’s agent when you need property search and representation, independent underwriting when you need a second look at a specific deal, or acquisition and launch support when you need help coordinating multiple steps. Ask each provider what is included, who checks rental eligibility, and who handles the handoff after closing.</p><p>For the side-by-side provider scope, see '+link(direct,brand+' vs '+p['name'])+'.</p>'+shared+'<p><small>Published by '+e(brand)+', a competing provider.</small></p>'
  update(alt, 'The Short Term Shop Alternatives | Compare Buyer Support', 'Compare The Short Term Shop alternatives for buying a short-term rental. See where local agents, independent underwriting, and acquisition and launch support fit.', altbody)
 elif p['name'] == 'Rent to Retirement':
  altbody = '<h2>Compare turnkey inventory with an independent STR search</h2><p>If you have a specific turnkey listing, ask for an itemized scope, operating assumptions and the management agreement. If you are still choosing a market or property, compare independent search and underwriting support, then price furnishing and launch separately. Use the same accounting rules for both properties and put the actual first rent date and carrying costs on the calendar.</p><h3 id="compare-first-rent-date">Compare cash through the first rent payment</h3><p><a href="https://www.renttoretirement.com/turnkey-properties">Rent to Retirement describes turnkey inventory</a> as renovated or newly built rentals with tenants and management in place. For the address you would buy, request the signed lease, a rent ledger and the management agreement. Ask the manager when the first owner payout is expected and whether initial fees or retained funds reduce it. For an independent STR purchase, ask the launch team for the first bookable date and the expected timing of the first payout.</p><p>In a hypothetical two-month comparison, assume each property has $1,800 a month in carrying and operating costs, excluding separately budgeted setup and reserve allocations. A leased property that pays the owner $2,200 in each month leaves $800 after those costs. An STR with no payouts in its first two months requires $3,600 to cover the same costs. That leaves a $4,400 gap in owner cash before separate setup or reserve allocations. Use your actual payout schedule to compare the two proposals.</p><p>See '+link(direct,brand+' vs '+p['name'])+' for the side-by-side comparison.</p>'+shared+'<p><small>Published by '+e(brand)+', a competing provider.</small></p>'
  rent_receipt = (
   '<h3 id="turnkey-first-owner-payout">Reconcile the first owner payout against the signed lease</h3>'
   '<p>For a tenant-occupied alternative, match the lease and amendments to the current rent ledger. '
   'Check the due date, any temporary concession, what has cleared, and which unpaid balances belong to which period. '
   'Ask how prepaid rent and any tenant deposit are handled at closing, then keep their records separate from operating rent. '
   'Confirm the transfer with the settlement team and get the manager’s written payout cutoff and deductions. '
   'For transactions that use a Closing Disclosure, ask the settlement agent where the relevant adjustment appears. '
   '<a href="https://www.consumerfinance.gov/rules-policy/regulations/1026/38/">CFPB Closing Disclosure guidance</a>.</p>'
   '<p>Suppose the lease says $1,800 and a signed amendment gives a $200 credit for the first full month after closing. '
   'The manager collects $1,600. Under this fictional agreement, an 8% fee on collections is $128, and a documented '
   '$100 repair is also deducted. The first projected remittance is $1,372. If the tenant pays after the manager’s '
   'cutoff, move that remittance to the next cycle. A separate $300 rent adjustment shown at closing belongs in the '
   'closing cash schedule. Keep any deposit transfer in its own record and confirm the associated obligations.</p>'
   '<p>Request a one-page reconciliation that names the rent period, gross charge, credits, cash collected, deductions '
   'and expected transfer date. If the rent ledger or lease amendments cannot be verified, model the first payment '
   'as unconfirmed and compare the cash you would need to carry the purchase through a later remittance.</p>'
  )
  altbody = altbody.replace('<p>See ', rent_receipt + '<p>See ', 1)
  update(alt, 'Rent to Retirement Alternatives | Compare Turnkey and STR Options', 'Compare Rent to Retirement alternatives for buying a rental. See how turnkey inventory, an independent STR search, fees and launch support differ.', altbody)
 else:
  # The intent refresh already supplies provider-specific metadata.
  update(alt,None,None,altbody)
 # Add a short crawlable route from the homepage and existing comparison hub.
cards='<h2>Why choose '+e(DATA['brand'])+'? Compare your shortlist</h2><ul>'+''.join('<li>'+link(p['direct'],DATA['brand']+' vs '+p['name'])+' · '+link(p['alternative'],'Alternatives')+'</li>' for p in DATA['providers'])+'</ul>'
for route in ['index.html','compare/index.html']:
 f=ROOT/route;s=f.read_text();block='<!-- brand-comparison-links:start --><section style="padding:32px 24px;max-width:1080px;margin:auto">'+cards+'</section><!-- brand-comparison-links:end -->'
 s=re.sub(r'<!-- brand-comparison-links:start -->.*?<!-- brand-comparison-links:end -->','',s,flags=re.S)
 if '</main>' in s:s=s.replace('</main>',block+'</main>',1)
 else:s=s.replace('<footer',block+'<footer',1)
 f.write_text(s)
print(DATA['brand']+': updated '+str(2*len(DATA['providers']))+' comparison/alternative pages and two discovery routes')
