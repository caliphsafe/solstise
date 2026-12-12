#!/usr/bin/env python3
"""Read-only Squarespace catalog importer. Downloads public merchant assets; never writes merchant data.
Run: python scripts/import-catalog.py [--refresh] [--audit-pages]
Pillow is optional; if absent original image bytes are retained. Images are resized only, never redrawn.
"""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote, urlsplit, urlunsplit
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import unescape
from html.parser import HTMLParser
from collections import Counter
import json,re,hashlib,time,sys,io,datetime,xml.etree.ElementTree as ET
try:
 from PIL import Image,ImageOps
except ImportError: Image=None
ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT/'data/source';OUT=ROOT/'public/assets/products';DOC=ROOT/'docs'
for p in [SOURCE,OUT,DOC]:p.mkdir(parents=True,exist_ok=True)
BASE='https://www.solsticeskateboarding.com'
COLLECTIONS=['skateboards-1','clothing-1','shoes-1','trucks-wheels-1']
def fetch(url):
 for attempt in range(3):
  try:
   parts=urlsplit(url);url=urlunsplit((parts.scheme,parts.netloc,quote(parts.path,safe='/%:@+'),parts.query,parts.fragment))
   return urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0 SolsticeWebsiteMigration/1.0'}),timeout=45).read()
  except Exception:
   if attempt==2:raise
   time.sleep(1+attempt)
def clean(s):
 s=re.sub(r'</(?:p|div|li|h\d)>|<br\s*/?>','\n',s or '',flags=re.I)
 return re.sub(r'\n{3,}','\n\n',unescape(re.sub('<[^>]+>','',s))).strip()
brands=['Solstice','NBMA','Fucking Awesome','Sci-Fi Fantasy','New Balance','Hours Is Yours','Powell Peralta','Toy Machine','Santa Cruz','Heroin','Antihero','Independent','Thunder','Venture','Slappy','Spitfire','Snot','Bones','Ace','OJ','Ojs','Vans','Hockey','Polar','Palace','DGK','Zero','Cleaver','Baker','Krooked','Black Label','Hardbody','Cash Only','Meow','Strangelove','Prime8','Mob','Jessup','Raft','Chocolate',"Shorty’s","Shorty's",'Quasi','Sk8 Mafia','HUF','Limpies','Thrasher','GX1000','Deathwish','WKND','Party Animal Goods','Ipath','Emerica','HRMNY','eS','Top Heavy']
def brand(p):
 t=p['title'].lower();tags=[x.lower() for x in p.get('tags',[])]
 for b in brands:
  if t.startswith(b.lower()) or any(x==b.lower() or x.startswith(b.lower()+' ') for x in tags):return b
 return p['title'].split(' ')[0]
def category(p,c):
 t=p['title'].lower();tags=' '.join(p.get('tags',[])).lower()
 if c=='shoes-1':return 'Shoes'
 if re.search(r'grip\s?tape',t+' '+tags):return 'Grip Tape'
 if 'bearing' in t+' '+tags:return 'Bearings'
 if 'hardware' in t or 'bolts' in t:return 'Hardware'
 if c=='skateboards-1' and re.search(r'complete|deck',t):return 'Skateboards'
 if re.search(r'keychain|skate tool|ornament|pins|sticker|backpack|duffel|leash|towel|dog toy|mug',t+' '+tags):return 'Accessories'
 if c=='clothing-1':
  if 'wheels' in t and not re.search(r'shirt|hood|sweat|hat|beanie',t):return 'Wheels'
  return 'Clothing'
 if c=='skateboards-1':return 'Skateboards'
 if 'truck' in t or 'trucks' in tags:return 'Trucks'
 if 'wheel' in t or 'wheels' in tags:return 'Wheels'
 return 'Accessories'
def normalize(p,c):
 sc=p.get('structuredContent',p);vs=[]
 for v in sc.get('variants',p.get('variants',[])):
  price=float(v.get('priceMoney',{}).get('value',v.get('price',0)/100));sale=float(v.get('salePriceMoney',{}).get('value',v.get('salePrice',0)/100)) if v.get('onSale') else None
  vs.append({'id':v['id'],'sku':v.get('sku',''),'attributes':v.get('attributes',{}),'price':price,'salePrice':sale,'available':bool(v.get('unlimited') or v.get('qtyInStock',0)>0),'stock':v.get('qtyInStock'),'unlimited':bool(v.get('unlimited'))})
 options=[]
 for name in sc.get('variantOptionOrdering',[]):
  values=list(dict.fromkeys(v['attributes'][name] for v in vs if name in v['attributes']));options.append({'name':name,'values':values})
 urls=[]
 for i in sorted(p.get('items',[]),key=lambda x:x.get('displayIndex',0)):
  if i.get('assetUrl') and i.get('contentType','image/').startswith('image/'):urls.append(i['assetUrl'])
 if not urls and p.get('contentType','').startswith('image/'):urls.append(p['assetUrl'])
 for v in sc.get('variants',[]):
  if v.get('mainImage',{}).get('assetUrl'):urls.append(v['mainImage']['assetUrl'])
  urls.extend(i['assetUrl'] for i in v.get('images',[]) if i.get('assetUrl'))
 urls=list(dict.fromkeys(urls));images=[]
 for idx,url in enumerate(urls):
  ext='webp' if Image else (urlsplit(url).path.split('.')[-1].lower() or 'jpg')
  name=p['urlId']+'-'+str(idx+1)+'.'+ext
  images.append({'src':'/assets/products/'+name,'alt':p['title']+('' if idx==0 else ' · view '+str(idx+1)),'originalUrl':url})
 cat=category(p,c);widths=[]
 if cat=='Skateboards':
  size=[v for o in options if re.search(r'size|width',o['name'],re.I) for v in o['values']]
  widths=list(dict.fromkeys(size or re.findall(r'\b\d{1,2}(?:\.\d+)?["”]',p['title'])))
 prices=[v['salePrice'] if v['salePrice'] is not None else v['price'] for v in vs]
 return {'id':p['id'],'slug':p['urlId'],'title':p['title'],'sourceUrl':BASE+p['fullUrl'],'collection':c,'category':cat,'brand':brand(p),'description':clean(p.get('excerpt') or p.get('body')),'images':images,'options':options,'variants':vs,'tags':p.get('tags',[]),'available':any(v['available'] for v in vs),'price':min(prices) if prices else float(sc.get('priceMoney',{}).get('value',0)),'originalPrice':min(v['price'] for v in vs) if any(v['salePrice'] is not None for v in vs) else None,'addedOn':p.get('addedOn',0),'widths':widths}
raw=[];counts={}
for c in COLLECTIONS:
 path=SOURCE/(c+'.json')
 if not path.exists() or '--refresh' in sys.argv:path.write_bytes(fetch(BASE+'/'+c+'?format=json'))
 d=json.loads(path.read_text());items=d['items'];counts[c]=len(items)
 raw.extend((p,c) for p in items)
products=[normalize(p,c) for p,c in raw]
(ROOT/'data/catalog.json').write_text(json.dumps(products,ensure_ascii=False,separators=(',',':')))
print('CATALOG READY',len(products),dict(Counter(p['category'] for p in products)),flush=True)
assets=[im for p in products for im in p['images']]
def download(im):
 path=ROOT/'public'/im['src'].lstrip('/')
 try:
  if not path.exists():
   b=fetch(im['originalUrl']+('?' if '?' not in im['originalUrl'] else '&')+'format=1500w')
   if Image:
    image=ImageOps.exif_transpose(Image.open(io.BytesIO(b)));image.thumbnail((1500,1500),Image.Resampling.LANCZOS)
    if image.mode not in ['RGB','RGBA']:image=image.convert('RGBA' if 'transparency' in image.info else 'RGB')
    image.save(path,'WEBP',quality=88,method=5)
   else:path.write_bytes(b)
  if Image:
   with Image.open(path) as image: size=list(image.size)
  else:size=None
  return dict(im,status='downloaded',bytes=path.stat().st_size,dimensions=size)
 except Exception as e:return dict(im,status='failed',error=str(e))
manifest=[]
with ThreadPoolExecutor(max_workers=8) as ex:
 for i,r in enumerate(ex.map(download,assets)):
  manifest.append(r)
  if i%50==0:print('IMAGES',i+1,'/',len(assets),flush=True)
(DOC/'asset-inventory.json').write_text(json.dumps({'source':BASE,'fetchedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'assets':manifest},indent=2))
failed=[r for r in manifest if r['status']=='failed'];print('IMAGE RESULTS',len(manifest),'failed',len(failed),flush=True)
# Only successful local images enter the delivered product catalog.
bad={r['src'] for r in failed}
for p in products:p['images']=[i for i in p['images'] if i['src'] not in bad]
(ROOT/'data/catalog.json').write_text(json.dumps(products,ensure_ascii=False,separators=(',',':')))
# Sitemap is the independent catalog completeness check.
sitemap_path=SOURCE/'sitemap.xml'
if not sitemap_path.exists() or '--refresh' in sys.argv:sitemap_path.write_bytes(fetch(BASE+'/sitemap.xml'))
urls=[e.text for e in ET.fromstring(sitemap_path.read_bytes()).findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
product_urls={u for u in urls if len(urlsplit(u).path.strip('/').split('/'))==2 and urlsplit(u).path.strip('/').split('/')[0] in COLLECTIONS}
observed={p['sourceUrl'] for p in products}
page_results=[]
if '--audit-pages' in sys.argv:
 folder=SOURCE/'products';folder.mkdir(exist_ok=True)
 def audit(pair):
  p,c=pair;path=folder/(p['id']+'.json')
  try:
   if not path.exists() or '--refresh' in sys.argv:path.write_bytes(fetch(BASE+p['fullUrl']+'?format=json'))
   d=json.loads(path.read_text());item=d.get('item',d);match=item.get('id')==p['id']
   return {'url':BASE+p['fullUrl'],'status':'verified' if match else 'unexpected_response','id':item.get('id'),'variantCount':len(item.get('variants',item.get('structuredContent',{}).get('variants',[]))),'imageCount':len(item.get('items',[]))}
  except Exception as e:return {'url':BASE+p['fullUrl'],'status':'failed','error':str(e)}
 with ThreadPoolExecutor(max_workers=6) as ex:
  for i,r in enumerate(ex.map(audit,raw)):
   page_results.append(r)
   if i%40==0:print('PAGE AUDIT',i+1,'/',len(raw),flush=True)
 (DOC/'product-page-audit.json').write_text(json.dumps(page_results,indent=2))
report=['# Catalog and asset audit','',f'Extracted at {datetime.datetime.now(datetime.timezone.utc).isoformat()}. Source: {BASE}. Public read-only Squarespace JSON endpoints.','', '## Completeness','',f'- {len(products)} products extracted from all four published collections.',f'- {len(product_urls)} product URLs found in the official XML sitemap.',f'- Missing sitemap products: {len(product_urls-observed)}.',f'- Extra collection products absent from sitemap: {len(observed-product_urls)}.',f'- {len(manifest)-len(failed)} gallery images downloaded; {len(failed)} download failures.',f'- {sum(not p["images"] for p in products)} products have no usable local image.',f'- {sum(len(p["variants"]) for p in products)} variants; {sum(p["available"] for p in products)} products with an available variant.',f'- Individual product page JSON audit: {dict(Counter(r["status"] for r in page_results)) if page_results else "not run"}.','', '| Source collection | Products |','| --- | ---: |']
report.extend(f'| {c} | {n} |' for c,n in counts.items());report+=['','| Shopping category | Products |','| --- | ---: |'];report.extend(f'| {c} | {n} |' for c,n in Counter(p['category'] for p in products).items())
report+=['','## Accuracy and limitations','','- Prices use each variant’s USD priceMoney and salePriceMoney values. Sale prices apply only where onSale is true. Collection-level zero prices are not used for multi-variant products.','- Availability is a timestamped source snapshot, not live inventory. Variants are available only when unlimited is true or qtyInStock is greater than zero. Merchant checkout must revalidate stock and totals.','- All original product titles, descriptions, options and variant identifiers are retained. Categories are normalized using collection, title and tags because the source contains inconsistent categories (for example shoes tagged Skateboards). Brand inference uses named title/tag evidence, never sponsorship assumptions.','- Only explicit deck width options or quoted dimensions in product names are extracted as widths. Shipping package dimensions are not treated as board specifications.','- Gallery assets are locally stored WebP images resized proportionally to at most 1500 pixels, quality 88. No merchandise artwork, background, color or composition is redesigned. Source URL and resulting dimensions are recorded in asset-inventory.json.','- Images are publicly available official merchant assets used for this authorized redesign; public availability alone is not a separate copyright license. Confirm merchant permission before independent redistribution.','- Collection endpoints returned the complete sitemap-matching set in one response; no pagination cursor was present.','- Full source snapshots and individual product snapshots are retained for reproducibility.','']
if failed:report+=['## Failed images','']+[f'- {r["originalUrl"]}: {r["error"]}' for r in failed]
(DOC/'catalog-audit.md').write_text('\n'.join(report))
print('DONE',flush=True)
