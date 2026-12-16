import re, json, glob
src=open('/home/claude/undead-coast/www/index.html').read()
allimg={}
for f in sorted(glob.glob('/home/claude/webtest2/ip/ip_*.js')):
    s=open(f).read(); allimg.update(json.loads(s[s.index('assign(window.__IMG,')+len('assign(window.__IMG,'):-2]))
h=src
i=h.find('</title>')+8
h=h[:i]+'\n<meta name="claude:search" content="Versión de prueba para navegador de un juego de supervivencia zombi en una costa mediterránea, vista isométrica en 3D. Se juega con teclado y ratón: registrar casas, romper muebles, curarse y esconderse de los zombis. Parecido a un Project Zomboid sencillo.">'+h[i:]
h=re.sub(r"url\((['\"]?)(a/[\w\-]+\.webp)\1\)",lambda m:'url("'+allimg[m.group(2)[2:]]+'")' if m.group(2)[2:] in allimg else m.group(0),h)
h=re.sub(r'src="a/([\w\-]+\.webp)"', lambda m: 'src="'+allimg.get(m.group(1),'a/'+m.group(1))+'"', h)
tags=''.join(f'<script src="ip/ip_{i}.js"></script>' for i in range(len(glob.glob('/home/claude/webtest2/ip/ip_*.js'))))
i=h.find('<script type="importmap">')
h=h[:i]+tags+'<script>'+open('/home/claude/shim.js').read()+'</script>\n'+h[i:]
open('/home/claude/webtest2/index.html','w').write(h); print('ok', len(h))
