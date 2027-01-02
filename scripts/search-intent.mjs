// Apply reviewed Search Console improvements after other renderers.
import {readFileSync,writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../',import.meta.url));
export const config=JSON.parse(readFileSync(new URL('./search-intent-config.json',import.meta.url),'utf8'));
const esc=s=>s.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;');
export function optimizeSearchIntent(html,path){
 const c=config[path];if(!c)return html;
 if(c.title){html=html.replace(/<title>[\s\S]*?<\/title>/i,()=>'<title>'+esc(c.title)+'</title>');}
 for(const [key,value] of [['description',c.description],['og:title',c.title],['twitter:title',c.title],['og:description',c.description],['twitter:description',c.description]]){
  if(!value)continue;
  const re=new RegExp('<meta\\s+(?:name|property)="'+key+'"\\s+content="[^"]*"\\s*/?>','i');
  const tag='<meta '+(key.startsWith('og:')?'property':'name')+'="'+key+'" content="'+esc(value)+'">';
  html=re.test(html)?html.replace(re,()=>tag):html.replace('</head>',()=>tag+'\n</head>');
 }
 if(c.h1)html=html.replace(/(<h1\b[^>]*>)[\s\S]*?(<\/h1>)/i,(_,a,b)=>a+esc(c.h1)+b);
 if(c.lead){
  const lead=/(<h1\b[^>]*>[\s\S]*?<\/h1>\s*<p class="lead">)[\s\S]*?<\/p>/i;
  if(!lead.test(html))throw new Error('Missing comparison lead: '+path);
  html=html.replace(lead,(_,start)=>start+esc(c.lead)+'</p>');
 }
 if(c.buyerGuide){
  const heading=c.headingId ? '<h2 id="'+esc(c.headingId)+'">' : '<h2>'+esc(c.beforeHeading)+'</h2>';
  if(!html.includes(heading))throw new Error('Missing buyer guide heading: '+path);
  const guide='<!-- buyer-guide:start -->'+c.buyerGuide+'<!-- buyer-guide:end -->';
  const marker=/<!-- buyer-guide:start -->[\s\S]*?<!-- buyer-guide:end -->/;
  html=marker.test(html)?html.replace(marker,()=>guide):html.replace(heading,()=>guide+heading);
 }
 if(c.body){
  const marker=/<!-- search-intent:start -->[\s\S]*?<!-- search-intent:end -->/;
  const block='<!-- search-intent:start --><section class="content-section section"><div class="container narrow wrap"><h2>'+esc(c.heading)+'</h2>'+c.body+'</div></section><!-- search-intent:end -->';
  html=marker.test(html)?html.replace(marker,()=>block):html.replace('</main>',()=>block+'\n</main>');
 }
 return html;
}
if(process.argv.includes('--write'))for(const path of Object.keys(config)){
 const file=root+path;const html=readFileSync(file,'utf8');writeFileSync(file,optimizeSearchIntent(html,path));
}
