#!/usr/bin/env python3
"""Paced, read-only product-page audit. Stops after repeated HTTP 429 rather than bypassing source throttles."""
import urllib.request,urllib.error,json,pathlib,time,sys
root=pathlib.Path(__file__).resolve().parents[1];out=root/'data/source/products';out.mkdir(exist_ok=True)
ps=[p for c in ['skateboards-1','clothing-1','shoes-1','trucks-wheels-1'] for p in json.loads((root/'data/source'/(c+'.json')).read_text())['items']]
results=[];limited=0
for n,p in enumerate(ps):
 q=out/(p['id']+'.json');url='https://www.solsticeskateboarding.com'+p['fullUrl'];cached=q.exists()
 try:
  if not cached:
   time.sleep(2.5)
   q.write_bytes(urllib.request.urlopen(url+'?format=json',timeout=40).read())
  d=json.loads(q.read_text());i=d.get('item',d)
  results.append({'url':url,'status':'verified' if i.get('id')==p['id'] else 'unexpected_response','id':i.get('id'),'variantMatch':i.get('variants')==p.get('variants'),'descriptionMatch':i.get('excerpt')==p.get('excerpt'),'imageCount':len(i.get('items',[])),'collectionImageCount':len(p.get('items',[]))})
 except urllib.error.HTTPError as e:
  results.append({'url':url,'status':'failed','error':str(e)})
  if e.code==429:
   limited+=1
   if limited>=3:
    print('Stopped after repeated rate limiting',flush=True);break
   print('Rate limited; pausing for60seconds',flush=True);time.sleep(60)
 except Exception as e:results.append({'url':url,'status':'failed','error':str(e)})
 (root/'docs/product-page-audit.json').write_text(json.dumps(results,indent=2))
 if n%10==0:print(n+1,len(ps),results[-1]['status'],flush=True)
print('DONE',len(results),flush=True)
