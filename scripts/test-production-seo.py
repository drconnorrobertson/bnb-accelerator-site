import tempfile,subprocess
from pathlib import Path
CHECK=Path(__file__).with_name('check-production-seo.py').resolve()
paths=['str-investing-for-business-owners','business-working-capital-before-str-purchase']
def run(mode):
 with tempfile.TemporaryDirectory() as d:
  r=Path(d);urls=[]
  for slug in paths:
   u='https://www.bnbaccelerator.com/blog/'+slug+'/';urls.append(u)
   p=r/'blog'/slug/'index.html';p.parent.mkdir(parents=True);p.write_text('<html><head><link rel="canonical" href="'+('https://example.com/' if mode=='canonical' else u)+'">'+('<meta name="robots" content="noindex,follow">' if mode=='noindex' else '')+'</head><body><h1>Test</h1>'+('<a href="/missing/">bad</a>' if mode=='link' else '')+'</body></html>')
  (r/'sitemap-blog.xml').write_text('<urlset>'+''.join('<url><loc>'+u+'</loc></url>' for u in urls+(urls[:1] if mode=='duplicate' else []))+'</urlset>')
  index_urls=['https://www.bnbaccelerator.com/sitemap-blog.xml']
  if mode=='unlisted':index_urls=[]
  if mode=='missing_child':index_urls.append('https://www.bnbaccelerator.com/sitemap-missing.xml')
  if mode=='duplicate_child':index_urls+=index_urls
  if mode=='foreign_child':index_urls=['https://example.com/sitemap-blog.xml']
  if mode!='missing_index':
   (r/'sitemap.xml').write_text('<sitemapindex>'+''.join('<sitemap><loc>'+u+'</loc></sitemap>' for u in index_urls)+'</sitemapindex>')
  result=subprocess.run(['python3',str(CHECK),str(r)],capture_output=True,text=True)
  assert (result.returncode==0)==(mode=='valid'),(mode,result.stdout,result.stderr)
for mode in ['valid','canonical','noindex','link','duplicate','unlisted','missing_child','duplicate_child','foreign_child','missing_index']:run(mode)
print('Production SEO regression fixtures passed: valid plus nine failure cases.')
