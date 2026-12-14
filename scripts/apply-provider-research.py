"""Retain current provider research after legacy comparison generators."""
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
def apply(target):
 blocks=json.loads((ROOT/'_gen/provider-comparison-blocks.json').read_text())
 for route,block in blocks.items():
  p=target/route.strip('/')/'index.html';s=p.read_text();s=re.sub(r'<!-- provider-research:start -->.*?<!-- provider-research:end -->','',s,flags=re.S);assert '</main>' in s,route;s=s.replace('</main>',block+'</main>')
  s=re.sub(r'<link\b[^>]*href="/assets/provider-research\.css"[^>]*>\s*','',s)
  if '/assets/provider-research.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/assets/provider-research.css">\n</head>')
  p.write_text(s)
 for path,marker,body in [
  ('compare/provider-directory/index.html','additional-pricing-guides','<section class="section-sm"><div class="wrap"><h2>Additional provider pricing guides</h2><p>Check current fees and quote terms for these management, co-ownership and training providers.</p><ul><li><a href="/compare/awning-pricing/">Awning pricing guide</a></li><li><a href="/compare/pacaso-pricing/">Pacaso pricing guide</a></li><li><a href="/compare/ember-flex-pricing/">Ember Flex pricing guide</a></li><li><a href="/compare/robuilt-pricing/">Robuilt Host Camp pricing guide</a></li><li><a href="/compare/str-profit-academy-pricing/">STR Profit Academy pricing guide</a></li><li><a href="/compare/str-university-pricing/">STR University pricing guide</a></li></ul></div></section>'),
  ('compare/index.html','provider-directory','<section class="section-sm"><div class="wrap"><h2>Compare STR providers, pricing and alternatives</h2><p><a href="/compare/provider-directory/">Compare acquisition teams, education, managers, software and related services</a> with 106 pricing guides and 106 alternatives guides grounded in official sources.</p></div></section>'),
  ('index.html','provider-directory','<section class="section-sm"><div class="wrap"><h2>Compare short-term rental providers</h2><p>Review acquisition services, education, management and software in the <a href="/compare/provider-directory/">STR provider pricing and alternatives directory</a>.</p></div></section>'),
  ('blog/index.html','video-discovery','<section class="section-sm"><div class="wrap"><h2>Watch source videos and compare your options</h2><p><a href="/blog/video-library/">Browse every discovered BNB Accelerator YouTube video by topic</a> or <a href="/compare/provider-directory/">browse the STR provider pricing and alternatives directory</a>.</p></div></section>')]:
  p=target/path;s=p.read_text();pattern=r'<!-- '+marker+r':start -->.*?<!-- '+marker+r':end -->';s=re.sub(pattern,'',s,flags=re.S);s=s.replace('</main>','<!-- '+marker+':start -->'+body+'<!-- '+marker+':end --></main>');p.write_text(s)
 comparisons = (
  ('awning', 'awning', 'Awning management pricing'),
  ('bnb-accelerator-vs-pacaso', 'pacaso', 'Pacaso share and ownership costs'),
  ('ember', 'ember-flex', 'Ember Flex pricing and rental-week costs'),
  ('bnb-accelerator-vs-robuilt', 'robuilt', 'Robuilt Host Camp tuition and enrollment'),
  ('str-profit-academy', 'str-profit-academy', 'STR Profit Academy tuition and enrollment'),
  ('str-university', 'str-university', 'STR University tuition and enrollment'),
 )
 for comparison, pricing, label in comparisons:
  route = f'/compare/{pricing}-pricing/'
  source = target / 'compare' / comparison / 'index.html'
  destination = target / route.strip('/') / 'index.html'
  assert destination.is_file(), route
  html = source.read_text()
  if f'href="{route}"' in html:
   continue
  assert '</main>' in html, source
  section = f'<section class="section-sm"><div class="wrap wrap-narrow"><h2>Check the provider costs</h2><p><a href="{route}">{label}</a></p></div></section>'
  source.write_text(html.replace('</main>', section + '</main>', 1))
 directory_route = '/compare/provider-directory/'
 directory = target / directory_route.strip('/') / 'index.html'
 directory_html = directory.read_text()
 for _, provider, _ in comparisons:
  pricing_route = f'/compare/{provider}-pricing/'
  alternatives_route = f'/compare/alternatives-to-{provider}/'
  pricing_item = rf'(href="{pricing_route}">[^<]+</a>)(</li>)'
  directory_html, count = re.subn(
   pricing_item, rf'\1 · <a href="{alternatives_route}">Compare alternatives</a>\2',
   directory_html, count=1,
  )
  assert count == 1, pricing_route
  for route in (pricing_route, alternatives_route):
   page = target / route.strip('/') / 'index.html'
   html = page.read_text()
   if f'href="{directory_route}"' in html:
    continue
   assert '</main>' in html, page
   link = f'<section class="section-sm"><div class="wrap wrap-narrow"><p><a href="{directory_route}">Browse the STR provider directory</a></p></div></section>'
   page.write_text(html.replace('</main>', link + '</main>', 1))
 directory_html = re.sub(
  r'<title>[^<]+</title>',
  '<title>STR Provider Directory: Pricing, Comparisons &amp; Alternatives | BNB Accelerator</title>',
  directory_html, count=1,
 )
 heading = '<h2>Additional provider pricing guides</h2>'
 directory_html = directory_html.replace(
  heading,
  '<h2>Six additional pricing and alternatives pairs</h2>',
  1,
 )
 directory.write_text(directory_html)
 matchup = '/compare/kleer-circle-vs-str-insights/'
 kleer = '/compare/kleer-circle-pricing/'
 insights = '/compare/str-insights-pricing/'
 buyer_paths = {
  matchup: f'<p>Before comparing proposals, review <a href="{kleer}">Kleer Circle pricing and terms</a> and <a href="{insights}">STR Insights pricing and terms</a>.</p>',
  kleer: f'<p>Comparing buyer support? See <a href="{matchup}">Kleer Circle vs STR Insights</a> for differences in scope and questions to ask each team.</p>',
  insights: f'<p>Comparing buyer support? See <a href="{matchup}">Kleer Circle vs STR Insights</a> for differences in scope and questions to ask each team.</p>',
 }
 for route, paragraph in buyer_paths.items():
  page = target / route.strip('/') / 'index.html'
  html = page.read_text()
  before, end, after = html.partition('</main>')
  assert end, route
  if paragraph not in before:
   section = f'<section class="section-sm"><div class="wrap wrap-narrow">{paragraph}</div></section>'
   page.write_text(before + section + end + after)
 review_route = '/reviews/kleer-circle-reviews/'
 review_page = target / review_route.strip('/') / 'index.html'
 assert review_page.is_file(), review_route
 pricing_page = target / kleer.strip('/') / 'index.html'
 html = pricing_page.read_text()
 if 'id="kleer-circle-review-link"' not in html:
  assert html.count('</main>') == 1, kleer
  link = f'<section class="section-sm"><div class="wrap wrap-narrow"><p id="kleer-circle-review-link">Before you sign, use the <a href="{review_route}">Kleer Circle reviews buyer guide</a> to compare public customer accounts with the refund, acquisition and launch terms in your written quote.</p></div></section>'
  pricing_page.write_text(html.replace('</main>', link + '</main>', 1))
 pricing_example = '/blog/airbnb-dynamic-pricing-tools/#pricing-tool-fees'
 for provider in ('pricelabs', 'beyond', 'wheelhouse'):
  page = target / 'compare' / f'{provider}-pricing' / 'index.html'
  html = page.read_text()
  if f'href="{pricing_example}"' in html:
   continue
  before, end, after = html.partition('</main>')
  assert end, page
  section = (
   '<section class="section-sm"><div class="wrap wrap-narrow"><p>Use the '
   f'<a href="{pricing_example}">flat versus percentage fee example</a> '
   'to compare costs in a slow month and a busy month using the terms quoted for your listings.</p></div></section>'
  )
  page.write_text(before + section + end + after)
 p=target/'sitemap.xml';s=p.read_text()
 if 'sitemap-providers.xml' not in s:
  close=re.search(r'</(?:\w+:)?sitemapindex>',s).group();prefix='ns0:' if 'ns0:sitemapindex' in s else '';s=s.replace(close,'<'+prefix+'sitemap><'+prefix+'loc>https://www.bnbaccelerator.com/sitemap-providers.xml</'+prefix+'loc></'+prefix+'sitemap>'+close);p.write_text(s)
 print(json.dumps({'preservedProviderOwners':len(blocks),'directoryLinked':True}))
if __name__=='__main__':apply(ROOT/(sys.argv[1] if len(sys.argv)>1 else 'public'))
