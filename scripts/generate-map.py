from pathlib import Path
import xml.etree.ElementTree as E
import math,html,json
root=Path(__file__).resolve().parents[1];r=E.parse(root/'data/source/map-osm.xml').getroot()
ns={n.attrib['id']:(float(n.attrib['lat']),float(n.attrib['lon'])) for n in r.findall('node')}
ways=[]
for w in r.findall('way'):
 t={v.attrib['k']:v.attrib['v'] for v in w.findall('tag')};p=[ns[n.attrib['ref']] for n in w.findall('nd') if n.attrib['ref'] in ns];ways.append((w.attrib['id'],t,p))
shop=(41.6351593,-70.9261391)
def make(name,W,H,bounds):
 lo,la,hi,ha=bounds
 def xy(p):return ((p[1]-lo)/(hi-lo)*W,(ha-p[0])/(ha-la)*H)
 def path(pts):return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in map(xy,pts))
 parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">Find Solstice on Purchase Street</title><desc id="desc">Geographically accurate downtown New Bedford street map. Solstice is at 801 Purchase Street, between William Street and Union Street. North is up. Street geometry from OpenStreetMap; shop position from the official Solstice site.</desc><defs><pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".6" fill="#151515" opacity=".12"/></pattern><clipPath id="frame"><rect width="{W}" height="{H}"/></clipPath></defs><rect width="{W}" height="{H}" fill="#f2ede3"/><rect width="{W}" height="{H}" fill="url(#dots)"/><g clip-path="url(#frame)">']
 for id,t,pts in ways:
  if 'building' in t and pts:parts.append(f'<path d="{path(pts)} Z" fill="#dbd5c9" stroke="#c6c0b5" stroke-width="1"/>')
 for id,t,pts in ways:
  if t.get('highway') in ['residential','tertiary','secondary','primary','unclassified','pedestrian','living_street'] and pts:
   parts.append(f'<path d="{path(pts)}" fill="none" stroke="#151515" stroke-width="17" stroke-linejoin="round"/><path d="{path(pts)}" fill="none" stroke="#f2ede3" stroke-width="12" stroke-linejoin="round"/>')
 # Labels remain anchored to real road geometry, selected away from the shop marker.
 anchors={'William Street':(41.635578,-70.92408),'Union Street':(41.6343,-70.9251),'Purchase Street':(41.6333,-70.9257),'Pleasant Street':(41.6360,-70.9274),'North Second Street':(41.6361,-70.9243),'North Water Street':(41.63645,-70.9230),'Spring Street':(41.63341,-70.9270)}
 for label,p in anchors.items():
  x,y=xy(p)
  if 70<x<W-70 and 80<y<H-60:
   rotate=-81 if label in ['Purchase Street','Pleasant Street','North Second Street','North Water Street'] else -6
   fs=15 if W>700 else 13
   parts.append(f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({rotate} {x:.1f} {y:.1f})" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="{fs}" fill="#151515" paint-order="stroke" stroke="#f2ede3" stroke-width="5">{label.upper()}</text>')
 x,y=xy(shop)
 parts.extend([f'<circle cx="{x}" cy="{y}" r="24" fill="#b92c32" stroke="#f2ede3" stroke-width="5"/><circle cx="{x}" cy="{y}" r="7" fill="#f2ede3"/>',f'<path d="M{x+18},{y+18} l40,45 h160" fill="none" stroke="#b92c32" stroke-width="3"/>',f'<rect x="{x+38}" y="{y+40}" width="190" height="47" fill="#b92c32" transform="rotate(-3 {x+38} {y+40})"/><text x="{x+50}" y="{y+72}" font-family="Arial,sans-serif" font-size="24" font-weight="900" fill="#fff">SOLSTICE</text>',f'<text x="{x+50}" y="{y+105}" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#151515" paint-order="stroke" stroke="#f2ede3" stroke-width="5">801 PURCHASE ST.</text>','</g>',f'<g transform="translate({W-45} 45)" fill="#151515"><path d="M0,-15 -7,9 0,4 7,9Z"/><text x="0" y="30" font-family="Arial" font-size="14" font-weight="700" text-anchor="middle">N</text></g>',f'<rect x="0" y="{H-38}" width="{W}" height="38" fill="#151515"/><text x="18" y="{H-14}" font-family="Arial,sans-serif" font-size="12" fill="#f2ede3">Map data © OpenStreetMap contributors · openstreetmap.org/copyright</text>','</svg>'])
 (root/'public/assets/editorial'/name).write_text(''.join(parts))
make('new-bedford-map-desktop.svg',1000,800,(-70.9296,41.6326,-70.921,41.6377))
make('new-bedford-map-mobile.svg',640,800,(-70.9289,41.6326,-70.9233,41.6379))
