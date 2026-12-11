import json, html
L=json.load(open('layout.json')); E=json.load(open('/home/claude/tests/map1.json'))
x0,z0,x1,z1=L['bounds']; W=x1-x0; H=z1-z0
C={'act':'#cbbfa6','res':'#f1dcae','com':'#f2b49a','ind':'#c9ced6','pub':'#bcd3e6','campo':'#cfe2b0','monte':'#b9cc98'}
T={'invernadero':'#dfeef0','pueblo':'#d9a35f','adosado':'#e0b874','chalet':'#e8c27a','bloque':'#c98a4f','local':'#e07a4f','nave':'#8f96a3','publico':'#6fa0c8','especial':'#c94f7c','cc':'#e07a4f','caseta':'#a08560'}
o=[f'<svg viewBox="{x0-5} {z0-5} {W+10} {H+10}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">',f'<rect x="{x0}" y="{z0}" width="{W}" height="{H}" fill="#dccfb2"/>']
o.append(f'<rect x="{x0}" y="45" width="{W}" height="{z1-45}" fill="#7fb6d6"/><rect x="{x0}" y="30" width="{W}" height="15" fill="#efe0b0"/>')
for d in L['districts']:
    a,b,c,e=d['r']; o.append(f'<rect x="{a}" y="{b}" width="{c-a}" height="{e-b}" fill="{C[d["k"]]}" opacity=".75" rx="3"/>')
for g in L['gardens']:
    a,b,c,e=g['r']; o.append(f'<rect x="{a}" y="{b}" width="{c-a}" height="{e-b}" fill="#8fbf5a" stroke="#5f8a35" stroke-width=".4"/>')
for r in L['roads']:
    o.append('<polyline points="'+' '.join(f'{x},{z}' for x,z in r['p'])+f'" fill="none" stroke="#6b6560" stroke-width="{r["w"]}" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>')
(a,b),(c,e)=L['rail']; o.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{e}" stroke="#2b2b2b" stroke-width="3"/><line x1="{a}" y1="{b}" x2="{c}" y2="{e}" stroke="#f4efe4" stroke-width="1.4" stroke-dasharray="3 3"/>')
for b in E['B']:
    n,a,bz,c,e,h=b
    if abs(bz)>200: continue
    o.append(f'<rect x="{a}" y="{bz}" width="{c-a}" height="{e-bz}" fill="#8a7d66" stroke="#3d342a" stroke-width=".4"/>')
for l in L['lots']:
    a,b,c,e=l['r']; o.append(f'<rect x="{a}" y="{b}" width="{c-a}" height="{e-b}" fill="{T[l["t"]]}" stroke="#3d342a" stroke-width=".35"/>')
    if l.get('piscina'): o.append(f'<rect x="{a+3}" y="{(b-6) if l["door"]=="S" else (e+2)}" width="7" height="4" fill="#5fb4e0"/>')
    if (c-a)*(e-b)>300: o.append(f'<text x="{(a+c)/2}" y="{(b+e)/2}" font-size="5" text-anchor="middle" dominant-baseline="middle" fill="#1d150c">{html.escape(l["n"])}</text>')
for d in L['districts']:
    a,b,c,e=d['r']; o.append(f'<text x="{a+2}" y="{b+7}" font-size="7" font-weight="700" fill="#2a1d10">{html.escape(d["n"])}</text>')
for p in L['points']:
    o.append(f'<circle cx="{p["x"]}" cy="{p["z"]}" r="1.6" fill="#1d150c"/><text x="{p["x"]+3}" y="{p["z"]-2}" font-size="5" font-style="italic" fill="#1d150c">{html.escape(p["n"])}</text>')
o.append(f'<g transform="translate({x0+5},{z1-10})"><rect width="100" height="2" fill="#1d150c"/><text y="-2" font-size="6">100 m</text></g>')
o.append('</svg>'); open('plano.svg','w').write(''.join(o))
