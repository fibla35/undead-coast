import sys, io, numpy as np, trimesh, pymeshlab
from PIL import Image
IN, OUT, NF = sys.argv[1], sys.argv[2], int(sys.argv[3]); TEX = int(sys.argv[4]) if len(sys.argv) > 4 else 1024
s = trimesh.load(IN, process=False); g = list(s.geometry.values())[0]; T = s.graph[s.graph.nodes_geometry[0]][0]
V = trimesh.transform_points(g.vertices, T); F = g.faces; UV = g.visual.uv
img = g.visual.material.baseColorTexture.convert('RGB').resize((TEX, TEX), Image.LANCZOS)
ms = pymeshlab.MeshSet(); ms.add_mesh(pymeshlab.Mesh(vertex_matrix=V, face_matrix=F, v_tex_coords_matrix=UV))
ms.compute_texcoord_transfer_vertex_to_wedge()
ms.meshing_merge_close_vertices(threshold=pymeshlab.PercentageValue(0.001))
ms.meshing_decimation_quadric_edge_collapse_with_texture(targetfacenum=NF, qualitythr=0.5, preserveboundary=False, optimalplacement=True, preservenormal=False, planarquadric=True)
for _ in range(3):
    if ms.current_mesh().face_number() > NF * 1.15: ms.meshing_decimation_quadric_edge_collapse_with_texture(targetfacenum=NF, qualitythr=0.3, preserveboundary=False, optimalplacement=True, planarquadric=True)
m = ms.current_mesh(); v = m.vertex_matrix(); f = m.face_matrix(); w = m.wedge_tex_coord_matrix().reshape(-1, 3, 2) if m.wedge_tex_coord_matrix().ndim == 2 and m.wedge_tex_coord_matrix().shape[0] == len(f) * 3 else m.wedge_tex_coord_matrix()
w = np.asarray(w).reshape(len(f), 3, 2)
nv = v[f.reshape(-1)]; nf = np.arange(len(nv)).reshape(-1, 3); nuv = w.reshape(-1, 2)
# soldar esquinas iguales (posición + uv)
key = np.round(np.hstack([nv, nuv]), 6); u, inv = np.unique(key, axis=0, return_inverse=True)
mesh = trimesh.Trimesh(vertices=u[:, :3], faces=inv.reshape(-1, 3), process=False)
mesh.visual = trimesh.visual.TextureVisuals(uv=u[:, 3:5], material=trimesh.visual.material.PBRMaterial(baseColorTexture=img, metallicFactor=0.0, roughnessFactor=0.85))
mesh.export(OUT); print(OUT, len(f), 'faces')
