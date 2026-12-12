import json,urllib.request,html,re,concurrent.futures,io
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
root=Path(__file__).resolve().parents[1];dest=root/'public/assets/editorial';dest.mkdir(parents=True,exist_ok=True)
d=json.loads((root/'data/source/home.json').read_text()); tags=re.findall('<img[^>]+>',d['mainContent']);items=[];seen=set()
names=['mindflowers-deck','nbma-harpoon','paul-revere','shoe-wall','parts-wall','floral-hats','shop-graphic']
for tag in tags:
 m=re.search(r'(?:^|\s)src="([^"]+)"',tag)
 if not m:continue
 u=html.unescape(m.group(1));key=u.split('?')[0]
 if key in seen:continue
 seen.add(key);alt=re.search('alt="([^"]*)"',tag);items.append({'name':names[len(items)] if len(items)<len(names) else 'editorial-'+str(len(items)),'url':u,'alt':html.unescape(alt.group(1)) if alt else ''})
items.extend([{'name':'logo-black','url':'https:'+d['website']['logoImageUrl'],'alt':'Solstice official wordmark'},{'name':'solstice-mark','url':'https:'+d['website']['socialLogoImageUrl'],'alt':'Solstice official social mark'},{'name':'25-years-video','url':'https://i.ytimg.com/vi/RS9bsG5VbD4/hqdefault.jpg','alt':'25 Years of Solstice official video thumbnail'}])
def run(x):
 try:
  req=urllib.request.Request(x['url'],headers={'User-Agent':'Mozilla/5.0'});b=urllib.request.urlopen(req,timeout=45).read();im=Image.open(io.BytesIO(b));im.thumbnail((1800,1800));p=dest/(x['name']+'.webp');im.save(p,'WEBP',quality=92);x.update(path='/assets/editorial/'+p.name,width=im.width,height=im.height);print(x['name'],im.size,flush=True)
 except Exception as e:x['error']=str(e);print('FAIL',x['name'],e,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(run,items))
(root/'docs/editorial-assets.json').write_text(json.dumps(items,indent=2))
thumbs=[]
for x in items:
 if 'path' not in x:continue
 im=Image.open(root/'public'/x['path'].lstrip('/')).convert('RGB');im.thumbnail((300,260));frame=Image.new('RGB',(330,310),'#eeeeee');frame.paste(im,((330-im.width)//2,0));ImageDraw.Draw(frame).text((10,280),x['name'],fill='black');thumbs.append(frame)
sheet=Image.new('RGB',(330*3,310*((len(thumbs)+2)//3)),'white')
for i,im in enumerate(thumbs):sheet.paste(im,((i%3)*330,(i//3)*310))
sheet.save('/tmp/editorial-contact-sheet.jpg')
