# Plano de Cala Morena ampliada (PC) en coordenadas del juego. x: oeste(-)→este(+), z: norte(-)→sur(+). El mar está al sur (z > 45).
import json, random
R = random.Random(7)
L = {'bounds': [-300, -420, 300, 60], 'districts': [], 'roads': [], 'lots': [], 'rail': [], 'points': [], 'gardens': []}
def D(id, name, x0, z0, x1, z1, kind): L['districts'].append(dict(id=id, n=name, r=[x0, z0, x1, z1], k=kind))
def road(pts, w=7, n=''): L['roads'].append(dict(p=pts, w=w, n=n))
def lot(t, x0, z0, x1, z1, door, name='', fl=1, **kw): L['lots'].append(dict(t=t, r=[x0, z0, x1, z1], door=door, n=name, fl=fl, **kw))
def pt(x, z, n, k='info'): L['points'].append(dict(x=x, z=z, n=n, k=k))
def garden(x0, z0, x1, z1, k): L['gardens'].append(dict(r=[x0, z0, x1, z1], k=k))

# --- barrios ---
D('A', 'Pueblo actual (móvil)', -95, -92, 110, 45, 'act')
D('I', 'Barrio de la Ladera', -55, -205, 50, -100, 'res')
D('O', 'Colegio y polideportivo', -150, -205, -65, -105, 'pub')
D('J', 'Barrio Nuevo', -285, -240, -160, -100, 'res')
D('L', 'Paseo marítimo y hotel', -290, -40, -100, 45, 'res')
D('K', 'Los Pinos ampliada', 45, -200, 178, -92, 'res')
D('M', 'Centro comercial La Rotonda', 195, -312, 292, -205, 'com')
D('N', 'Polígono El Algarrobo', 125, -45, 290, 40, 'ind')
D('P', 'Huertas familiares y vía del tren', -290, -415, 290, -320, 'campo')
D('W', 'Pinar del Faro (ampliado)', -100, -95, -55, 20, 'monte')

# --- carreteras ---
road([(95, -38), (185, -55), (185, -240)], 8, 'Carretera de entrada')
road([(185, -240), (185, -420)], 8, 'Carretera de la costa (→ mapa 3)')
road([(185, -240), (290, -240)], 7, 'Calle del centro comercial')
road([(185, -240), (-40, -240), (-285, -240)], 6, 'Camino de las huertas')
road([(0, -92), (0, -205)], 6, 'Calle Mayor de la Ladera (en cuesta)')
for zs in (-120, -147, -174):
    road([(-52, zs), (48, zs)], 5, 'Calle de la Ladera')
road([(-62, -92), (-62, -205)], 6, 'Avenida del Colegio')
road([(-160, -100), (-62, -100), (-25, -88)], 7, 'Calle del Barrio Nuevo')
for zs in (-130, -165, -200):
    road([(-280, zs), (-165, zs)], 6, 'Calle de los adosados')
road([(-55, 20), (-290, 22)], 8, 'Paseo marítimo')
road([(-62, 20), (-62, -92)], 5, 'Camino del pinar')
road([(62, -92), (62, -200)], 6, 'Avenida de Los Pinos')
for zs in (-115, -150, -185):
    road([(62, zs), (178, zs)], 5, 'Calle de los chalets')
road([(95, 0), (290, 0)], 8, 'Calle del polígono')
road([(200, -45), (200, 40)], 7, 'Calle de las naves')

# --- vía del tren ---
L['rail'] = [(-300, -335), (300, -335)]
pt(-20, -343, 'Apeadero de Cala Morena', 'tren'); pt(-185, -335, 'Tren parado', 'tren'); pt(185, -335, 'Paso a nivel', 'info')

# --- Ladera: casas de pueblo de 2 plantas entre medianeras, a los dos lados de cada calle ---
for zs in (-120, -147, -174):
    for side in (-1, 1):
        z_in, z_out = (zs - 3.5, zs - 13.5) if side < 0 else (zs + 3.5, zs + 13.5)
        x = -50
        while x < 44:
            if -5 < x < 5: x = 5; continue  # la calle Mayor baja por el centro
            n = R.choice([3, 3, 4])           # manzanas de 3-4 casas pegadas
            for i in range(n):
                w = R.choice([7, 8, 8, 9]); 
                if x + w > 46: break
                zz = sorted([z_in, z_out])
                shop = R.random() < 0.13
                lot('pueblo', x, zz[0], x + w, zz[1], 'N' if side > 0 else 'S', 'Casa con tienda' if shop else 'Casa de pueblo', 2, shop=shop)
                x += w
            x += 2.5  # callejón
pt(0, -200, 'Depósito de agua', 'agua'); lot('especial', 22, -200, 34, -190, 'S', 'Ermita de la Ladera', 1)
lot('especial', -6, -205, 6, -195, 'S', 'Depósito de agua', 1)

# --- Colegio, polideportivo ---
lot('publico', -140, -200, -95, -178, 'S', 'Colegio (centro de evacuación)', 2)
lot('publico', -140, -165, -110, -150, 'E', 'Polideportivo (vestuarios)', 1)
pt(-95, -135, 'Campo de fútbol', 'info'); garden(-90, -200, -72, -186, 'huerto escolar')

# --- Barrio Nuevo: filas de adosados con jardincito, bloque de correos, veterinaria ---
for zs in (-130, -165, -200):
    for side in (-1, 1):
        zz = (zs - 14, zs - 4) if side < 0 else (zs + 4, zs + 14)
        for i in range(10):
            x0 = -278 + i * 11
            lot('adosado', x0, zz[0], x0 + 6.5, zz[1], 'S' if side < 0 else 'N', 'Adosado', 2, sotano=(i % 3 == 0))
lot('bloque', -155, -96, -127, -82, 'N', 'Bloque de correos (4 plantas)', 4)
lot('local', -122, -95, -104, -84, 'N', 'Clínica veterinaria', 1)
lot('local', -185, -95, -165, -84, 'N', 'Guardería (cerrada)', 1)

# --- Paseo marítimo y hotel ---
lot('especial', -205, -20, -160, 5, 'S', 'Hotel Sol de la Cala (4 plantas)', 4)
lot('bloque', -260, -15, -230, 5, 'S', 'Apartamentos de playa A (3 plantas)', 3)
lot('bloque', -140, -15, -110, 5, 'S', 'Apartamentos de playa B (3 plantas)', 3)
for i, n in enumerate(['Heladería', 'Alquiler de bicis', 'Tienda de surf', 'Bar de playa', 'Quiosco']):
    x0 = -285 + i * 33
    if -205 < x0 < -150: x0 += 60
    lot('local', x0, 8, x0 + 10, 15, 'S', n, 1)
garden(-200, -20, -165, -18, 'azotea del hotel (huerto urbano)')

# --- Los Pinos ampliada: chalets de 2 plantas con piscina, garaje y cobertizo ---
k = 0
for zs, sides in ((-115, (1,)), (-150, (-1, 1)), (-185, (-1, 1))):
    for side in sides:
        for i in range(3):
            x0 = 70 + i * 36
            z0 = zs + 5 if side > 0 else zs - 17
            k += 1
            lot('chalet', x0, z0, x0 + 13, z0 + 10, 'N' if side > 0 else 'S', f'Chalet {k}', 2, piscina=True, solar=(k in (2, 7, 11)))
            garden(x0 + 15, z0, x0 + 25, z0 + 10, 'jardín (cavar)')
lot('local', 66, -98, 76, -93, 'E', 'Caseta del vigilante (cuadro de llaves)', 1)

# --- Centro comercial ---
lot('cc', 200, -300, 288, -252, 'S', 'Centro comercial La Rotonda (2 plantas)', 2)
pt(240, -225, 'Aparcamiento', 'info'); pt(290, -276, 'Muelle de carga', 'info'); pt(185, -240, 'Rotonda', 'info')
lot('local', 150, -275, 170, -262, 'E', 'Gasolinera nueva', 1)

# --- Polígono ---
for n, x0, z0, w, d in [('Cooperativa agrícola', 135, -34, 40, 25), ('Almacén de materiales', 212, -34, 35, 25),
                        ('Parque de bomberos', 255, -34, 30, 22), ('Desguace (patio)', 135, 8, 50, 30), ('Nave 1', 212, 8, 30, 20), ('Nave 2', 255, 8, 30, 20)]:
    lot('nave', x0, z0, x0 + w, z0 + d, 'S' if z0 < 0 else 'N', n, 1, solar=(n == 'Cooperativa agrícola'))
# --- Campo entre las huertas y el pueblo ---
D('Q', 'Almendros y algarrobos (frutales)', -290, -312, 40, -250, 'campo')
D('V', 'Invernaderos del vivero', 45, -312, 170, -252, 'campo')
for i in range(6):
    x0 = 55 + (i % 3) * 38; z0 = -305 if i < 3 else -278
    lot('invernadero', x0, z0, x0 + 30, z0 + 20, 'S', 'Invernadero', 1); garden(x0 + 2, z0 + 2, x0 + 28, z0 + 18, 'invernadero')
lot('caseta', 40, -262, 52, -254, 'S', 'Casa del vivero', 1)
for i in range(4): lot('caseta', -250 + i * 80, -285, -242 + i * 80, -279, 'S', 'Caseta de aperos', 1)

# --- Huertas familiares ---
for i in range(26):
    x0 = -280 + (i % 13) * 36; z0 = -405 if i < 13 else -372
    if 160 < x0 < 205: continue
    garden(x0, z0, x0 + 30, z0 + 26, 'huerta familiar'); lot('caseta', x0 + 24, z0 + 1, x0 + 29, z0 + 5, 'S', 'Caseta de huerto', 1)

json.dump(L, open('layout.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(L['lots']), Counter(l['t'] for l in L['lots']))
