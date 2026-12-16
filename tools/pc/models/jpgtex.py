import trimesh, io, sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
s=trimesh.load(src,process=False)
for g in s.geometry.values():
    m=g.visual.material; im=m.baseColorTexture.convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=88); b.seek(0); j=Image.open(b); j.load(); j.format='JPEG'
    m.baseColorTexture=j
s.export(dst)
