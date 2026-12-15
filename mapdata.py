import json
import xml.etree.ElementTree as ET
from pathlib import Path

root = ET.parse(Path(__file__).with_name('campus.osm')).getroot()
nodes = {n.get('id'): (round((float(n.get('lon'))+83.013)*85390, 2),
                       round((float(n.get('lat'))-40.004)*111035, 2))
         for n in root.findall('node')}

def tags(e):
    return {t.get('k'): t.get('v') for t in e.findall('tag')}

ways = [(tags(w), [nodes[n.get('ref')] for n in w.findall('nd')])
        for w in root.findall('way')]
def inside(p):
    return -360 < p[0] < 361 and -200 < p[1] < 263

def simplify(p):
    out = []
    for c in p:
        while len(out)>=2:
            a,b = out[-2:]
            dx,dy = c[0]-a[0],c[1]-a[1]
            if abs(dx*(b[1]-a[1])-dy*(b[0]-a[0])) > .22*(dx*dx+dy*dy)**.5:
                break
            out.pop()
        out.append(c)
    return out

def export():
    buildings, paths, courts = [], [], []
    for t,p in ways:
        if not any(map(inside,p)):
            continue
        name = t.get('name','')
        if t.get('building') not in (None,'no') and p[0]==p[-1]:
            floors = int(t.get('building:levels', 4 if name else 1))
            buildings.append([name, floors, t.get('building'), simplify(p)[:-1]])
        elif 'highway' in t and t['highway'] not in ('construction','proposed'):
            paths.append([t['highway'],t.get('area')=='yes',name=='Oak Walk',p])
        elif t.get('sport') in ('basketball','beachvolleyball'):
            courts.append([t['sport'],p])
    trees = [nodes[n.get('id')] for n in root.findall('node')
             if tags(n).get('natural')=='tree' and inside(nodes[n.get('id')])]
    print(json.dumps(dict(buildings=buildings,paths=paths,trees=trees,courts=courts)))

if __name__ == '__main__':
    export()
