# 2º nivel v2 (v101) — construcción desde cero sobre v99.
# Sim: x→Riquelme, y arriba, z→O'Higgins. Blender: X=x, Y=-z, Z=y. Exporta glTF con export_yup (coordenadas del sim).
# Materiales: SOLO ids de la biblioteca (docs/materiales.json v2). El nombre del material = id; el simulador los
# reemplaza por la instancia de la biblioteca (o la de la trastienda/cáscara cuando ya existe).
# Ids "CASCARA_*" y "CUBIERTA_EXISTENTE" = reutilizar el material exacto de la cáscara / cubierta actual (no son nuevos).
import bpy, bmesh, math, os, json
F = 3.4          # piso del 2º nivel (cara superior de la losa existente)
C = 7.0          # cara inferior del cielo de hormigón (3,6 m sobre el piso: oficinas 3,0 m como las cámaras + 0,6 m de servicios)
HR = 3.0         # alto de oficinas y salas = alto de las cámaras de frío (kit78_tras_panel: 0–3,0 m, medido en el sim)
COLS = []        # rectángulos de colisión 2D (x0,x1,z0,z1) para la primera persona en el 2º nivel
OUT = r"C:\Users\eliza\Desktop\Cowork\Proyect 3D\n2"
os.makedirs(OUT, exist_ok=True)
SHELL = json.loads(r'''{"este": [-46.48, -46.32, 3.4, 9.9, 18.2, 69.0], "sur": [-59.2, -46.4, 3.4, 10.3, 68.92, 69.08]}''')   # muros de la cáscara a reconstruir con aberturas (medidos en el sim)

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
for m in list(bpy.data.materials): bpy.data.materials.remove(m)

# color de previsualización en Blender (el sim usa la biblioteca)
PREV = {'PISO_N2_PORCELANATO': '#d6cdc7', 'PISO_N2_PORCELANATO_DAMERO': '#b5aeab', 'MURO_PINTURA_BLANCA': '#e4e2dc',
        'MURO_FRANJA_PRIME': '#0F4C5C', 'ZOCALO_METALICO': '#c4c7c7', 'HORMIGON_LOSA': '#8d8b86', 'HORMIGON_PILAR': '#9a9893',
        'PANEL_FRIGORIFICO': '#f2f2f0', 'GALVANIZADO_LISO': '#ced0ce', 'BANDEJA_PERFORADA': '#c8c9c9', 'BANDEJA_REJILLA': '#d0d0d0',
        'INOX': '#e5e6e7', 'ACERO_PINTADO_BLANCO': '#f3f3f1', 'ALUMINIO_NATURAL': '#aeb4b7', 'NEGRO_MATE': '#1c1d1f',
        'VIDRIO_INTERIOR': '#c4d3d7', 'LED_TUBO': '#ffffff', 'PUERTA_INTERIOR': '#9aa2a5', 'PLASTICO_COLOR_ROJO': '#b3261e',
        'PLASTICO_COLOR_BLANCO': '#eeeeea', 'FRANJAS_SEGURIDAD': '#e3b81f', 'NARIZ_PELDANO': '#e3b81f', 'GOMA_NEGRA': '#111111',
        'TABLERO_METALICO': '#c9cdcc', 'PERSIANA_TELA': '#eceae4', 'PANEL_GRAFICA_PRIME': '#2A9D8F',
        'CASCARA_MURO': '#3a3c40', 'CUBIERTA_EXISTENTE': '#7d7f80', 'PISO_BALDOSA_GRANITICA': '#959595'}
GEO = {k: [[], [], []] for k in PREV}

def _uv(p, n):
    ax = max(range(3), key=lambda i: abs(n[i]))
    if ax == 0: return (p[2], p[1])
    if ax == 2: return (p[0], p[1])
    return (p[0], p[2])

def poly8(mat, P):
    V, Fc, U = GEO[mat]; b = len(V)
    for p in P: V.append((p[0], -p[2], p[1]))
    for q in [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
        Fc.append(tuple(b+i for i in q))
        a, c, d = P[q[0]], P[q[1]], P[q[2]]
        u = [c[i]-a[i] for i in range(3)]; v = [d[i]-a[i] for i in range(3)]
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        U.append([_uv(P[i], n) for i in q])

def box(mat, x0, x1, y0, y1, z0, z1):
    if x0 > x1: x0, x1 = x1, x0
    if z0 > z1: z0, z1 = z1, z0
    if x1-x0 < 1e-4 or y1-y0 < 1e-4 or z1-z0 < 1e-4: return
    poly8(mat, [(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)])

def tube(mat, p0, p1, r):
    import mathutils as mu
    a = mu.Vector(p0); b = mu.Vector(p1); d = (b-a).normalized()
    up = mu.Vector((0,1,0)) if abs(d.y) < .9 else mu.Vector((1,0,0))
    s = d.cross(up).normalized()*r; t = d.cross(s).normalized()*r
    c = [(-1,-1),(1,-1),(1,1),(-1,1)]
    poly8(mat, [tuple(a+s*i+t*j) for i, j in c] + [tuple(b+s*i+t*j) for i, j in c])

def W(axis, c, t, a, b, y0, y1, mat):
    """caja de muro: axis 'z' = muro a lo largo de z con x=c; 'x' = a lo largo de x con z=c"""
    if axis == 'z': box(mat, c-t/2, c+t/2, y0, y1, a, b)
    else:           box(mat, a, b, y0, y1, c-t/2, c+t/2)

# ---------- tabique con franja PrimesMart (0–1,2 m), perfil metálico y blanco; aberturas
def tabique(axis, c, a, b, ops=(), t=.1, top=None, franja=True, mat_full=None):
    top = HR if top is None else top
    def seg(s0, s1, y0, y1):
        if s1-s0 < 1e-4 or y1-y0 < 1e-4: return
        if y0 == 0: COLS.append([c-t/2, c+t/2, s0, s1] if axis == 'z' else [s0, s1, c-t/2, c+t/2])
        if mat_full: W(axis, c, t, s0, s1, F+y0, F+y1, mat_full); return
        cuts = [(0, 1.2, 'MURO_FRANJA_PRIME'), (1.2, 1.26, 'ZOCALO_METALICO'), (1.26, 99, 'MURO_PINTURA_BLANCA')] if franja else [(0, 99, 'MURO_PINTURA_BLANCA')]
        for c0, c1, m in cuts:
            lo, hi = max(y0, c0), min(y1, c1)
            if hi-lo > 1e-4:
                W(axis, c, t+(.012 if m == 'ZOCALO_METALICO' else 0), s0, s1, F+lo, F+hi, m)
    cur = a
    for (s0, s1, y0, y1, k) in sorted(ops):
        seg(cur, s0, 0, top)
        seg(s0, s1, 0, y0); seg(s0, s1, y1, top)
        abertura(axis, c, t, s0, s1, y0, y1, k)
        cur = s1
    seg(cur, b, 0, top)

def abertura(axis, c, t, a, b, y0, y1, k):
    def B(m, a_, b_, ya, yb, th, off=0):
        W(axis, c+off, th, a_, b_, F+ya, F+yb, m)
    fw = .05
    if k in ('puerta', 'celosia', 'franjas', 'vidrio'):
        hoja = {'puerta': 'PUERTA_INTERIOR', 'celosia': 'PUERTA_INTERIOR', 'franjas': 'FRANJAS_SEGURIDAD', 'vidrio': 'VIDRIO_INTERIOR'}[k]
        B(hoja, a+fw, b-fw, y0, y1-fw, .04)
        if k == 'celosia':   # lamas
            n = int((y1-y0-.3)/.05)
            for i in range(n):
                yy = y0+.15+i*.05
                B('PUERTA_INTERIOR', a+fw+.04, b-fw-.04, yy, yy+.012, .06)
        for e in (a, b-fw): B('ALUMINIO_NATURAL', e, e+fw, y0, y1, t+.02)
        B('ALUMINIO_NATURAL', a, b, y1-fw, y1, t+.02)
        if k != 'vidrio':
            hx = b-fw-.1
            for side in (-1, 1): B('NEGRO_MATE', hx-.06, hx+.06, y0+1.0, y0+1.03, .02, off=side*(.04))
    elif k == 'ventana':
        B('VIDRIO_INTERIOR', a+fw, b-fw, y0+fw, y1-fw, .012)
        for e in (a, b-fw): B('ALUMINIO_NATURAL', e, e+fw, y0, y1, t+.02)
        B('ALUMINIO_NATURAL', a, b, y0, y0+fw, t+.04); B('ALUMINIO_NATURAL', a, b, y1-fw, y1, t+.02)
        m = (a+b)/2; B('ALUMINIO_NATURAL', m-.02, m+.02, y0, y1, t+.03)
    elif k == 'vano':
        for e in (a, b-fw): B('ALUMINIO_NATURAL', e, e+fw, y0, y1, t+.02)
        B('ALUMINIO_NATURAL', a, b, y1-fw, y1, t+.02)

# ======================= PISO =======================
XW, XE = -59.2, -46.4            # bordes de la losa (cáscara)
XEi = -46.50                     # cara interior del muro de ventanas (plano interior de la cáscara x -46,48 + revestimiento)
XWi = -59.04                     # cara interior del muro oeste (muros_edificio llegan a x -59,05)
XF = -48.8                       # frente de salas hacia el pasillo
box('PISO_N2_PORCELANATO', XWi, XEi, F-.02, F+.006, 18.28, 64.2)
box('PISO_N2_PORCELANATO', XWi, -54.8, F-.02, F+.006, 64.2, 68.92)
box('PISO_N2_PORCELANATO', XF, XEi, F-.02, F+.006, 64.2, 68.92)
box('PISO_N2_PORCELANATO_DAMERO', -54.8, XF, F-.02, F+.007, 64.2, 68.92)

# ======================= CIELO DE HORMIGÓN (losa a la vista) =======================
box('HORMIGON_LOSA', XW, XE, C, C+.25, 18.12, 69.08)

# ======================= PILARES (continuación de la trastienda; fila este pegada al muro de ventanas) =======================
PZ_E = [18.25, 26.07, 33.75, 41.33, 48.95, 56.95]
PZ_W = [18.25, 26.07, 33.75, 41.33, 48.95, 56.95, 60.94, 65.0]
PIL = []
for z in PZ_E:
    x1 = XEi; x0 = x1-.6
    z0, z1 = max(18.2, z-.3), z+.3
    box('HORMIGON_PILAR', x0, x1+.01, F, C+.01, z0, z1); PIL.append([round((x0+x1)/2, 3), z]); COLS.append([x0, x1, z0, z1])
# fila oeste: ya existe en el sim (estructura_2, material pilar_hormigon, hasta 6,25 m); el bloque JS la prolonga hasta el cielo

# ======================= SALAS (alto HR, con tapa) =======================
T = .1
# frente hacia el pasillo
# casino: muro de vidrio z 21.5–28.2
for i in range(6):
    a = 21.5+i*(28.2-21.5)/6; b = a+(28.2-21.5)/6
    if i == 5: abertura('z', XF, T, a, b, 0, 2.4, 'vidrio')
    else:
        box('VIDRIO_INTERIOR', XF-.006, XF+.006, F+.05, F+2.36, a+.03, b-.03)
        box('ALUMINIO_NATURAL', XF-.03, XF+.03, F, F+2.4, a, a+.04)
    box('ALUMINIO_NATURAL', XF-.03, XF+.03, F+2.36, F+2.42, a, b)
    box('ALUMINIO_NATURAL', XF-.03, XF+.03, F, F+.05, a, b)
box('ALUMINIO_NATURAL', XF-.03, XF+.03, F, F+2.4, 28.16, 28.2)
box('MURO_PINTURA_BLANCA', XF-T/2, XF+T/2, F+2.42, F+HR, 21.5, 28.2)
# frigorífico del casino (panel)
tabique('z', XF, 28.2, 31.2, [(29.1, 30.4, 0, 2.2, 'puerta')], mat_full='PANEL_FRIGORIFICO')
# resto del frente
tabique('z', XF, 31.2, 64.2, [
    (32.0, 32.9, 0, 2.1, 'celosia'), (36.0, 36.9, 0, 2.1, 'celosia'),     # baños
    (40.1, 41.1, 0, 2.1, 'vano'),                                         # termos
    (44.9, 46.5, 0, 2.2, 'vano'),                                         # casilleros
    (49.6, 50.5, 0, 2.1, 'puerta'), (51.0, 53.6, 1.0, 2.2, 'ventana'),    # oficina 1
    (54.6, 55.5, 0, 2.1, 'puerta'), (56.0, 58.6, 1.0, 2.2, 'ventana'),    # oficina 2
    (59.6, 60.5, 0, 2.1, 'puerta'), (61.0, 63.6, 1.0, 2.2, 'ventana')])   # oficina 3
# tabiques entre salas
for z in (28.2, 31.2, 35.2, 39.2, 42.2, 49.2, 54.2, 59.2):
    tabique('x', z, XW, XF, [])
tabique('x', 64.2, -54.8, XF, [])                                          # oficina 3 / descanso
tabique('z', -54.8, 59.2, 69.0, [(65.0, 65.9, 0, 2.1, 'puerta'), (66.4, 68.4, 1.0, 2.2, 'ventana')])  # sala de reuniones
# sala eléctrica al final del pasillo
tabique('x', 21.5, XF, XEi, [(-48.2, -47.3, 0, 2.1, 'franjas')], mat_full='MURO_PINTURA_BLANCA')
tabique('z', XF, 18.2, 21.5, [], franja=False)
# muro oeste interior (cara de las salas contra la cáscara): blanco, sin franja
box('MURO_PINTURA_BLANCA', XWi, XWi+.012, F, C, 18.28, 68.92)
box('MURO_PINTURA_BLANCA', XWi, XEi, F, C, 18.28, 18.292)                 # cara interior del muro norte (cáscara oscura)
COLS += [[XW, XWi+.2, 18.0, 69.2], [XW, XE, 18.0, 18.45], [XEi-.2, XE, 18.0, 69.2]]
# tapas de las salas (mismo alto que las cámaras; encima quedan los servicios)
for (x0, x1, z0, z1) in [(XWi, XF, 18.29, 64.2), (XWi, -54.8, 64.2, 68.92), (XF, XEi, 18.29, 21.5)]:
    box('MURO_PINTURA_BLANCA', x0, x1+.05, F+HR, F+HR+.08, z0, z1)
# cara del pasillo bajo las tapas que da al descanso (z 64.2 en x -54.8..-48.8 ya es tabique)

# ======================= SERVICIOS SOBRE LAS SALAS =======================
YS = F+HR+.08          # cara superior de las tapas
def bandeja(eje, c, s0, s1, y, w=.3, mat='BANDEJA_PERFORADA'):
    if eje == 'z':
        box(mat, c-w/2, c+w/2, y, y+.012, s0, s1)
        box(mat, c-w/2, c-w/2+.012, y, y+.08, s0, s1); box(mat, c+w/2-.012, c+w/2, y, y+.08, s0, s1)
        s = s0+.4
        while s < s1:
            box('GALVANIZADO_LISO', c-w/2-.05, c+w/2+.05, y-.04, y, s, s+.04)
            for xx in (c-w/2-.04, c+w/2+.03): box('GALVANIZADO_LISO', xx, xx+.01, y-.04, C, s+.015, s+.025)
            s += 1.5
    else:
        box(mat, s0, s1, y, y+.012, c-w/2, c+w/2)
        box(mat, s0, s1, y, y+.08, c-w/2, c-w/2+.012); box(mat, s0, s1, y, y+.08, c+w/2-.012, c+w/2)
# bandeja principal sobre el frente de las salas (sale del tablero general por la sala de reuniones)
bandeja('z', XF-.35, 21.0, 68.6, YS+.3)
# red húmeda (tubo rojo) a lo largo del pasillo, sobre las tapas
tube('PLASTICO_COLOR_ROJO', (XF-.75, YS+.2, 19.0), (XF-.75, YS+.2, 68.7), .045)
for z in range(20, 69, 3):
    box('GALVANIZADO_LISO', XF-.77, XF-.73, YS+.25, C, z, z+.03)
# cables de oficinas (tubería negra) bajando de la bandeja a cada oficina
for z in (51.8, 56.8, 61.8, 66.0):
    tube('NEGRO_MATE', (XF-.3, YS+.3, z), (XF-.3, YS+.02, z), .012)
    tube('NEGRO_MATE', (XF-.4, YS+.3, z+.08), (XF-.4, YS+.02, z+.08), .012)
# aires acondicionados de las oficinas (unidades sobre las tapas) + tubería de cobre aislada
for (x, z) in ((-52.0, 51.7), (-52.0, 56.7), (-51.8, 61.7), (-57.0, 64.0)):
    box('PLASTICO_COLOR_BLANCO', x-.45, x+.45, YS, YS+.32, z-.3, z+.3)
    box('NEGRO_MATE', x-.38, x+.38, YS+.05, YS+.27, z+.3, z+.302)       # rejilla
    tube('NEGRO_MATE', (x+.45, YS+.12, z), (XF-.9, YS+.12, z), .02)
# subida del tablero general: la arma el bloque JS en tiempo de ejecución (busca el tablero en la escena)

# ======================= TABLEROS DEL PASILLO =======================
for i in range(3):
    a = 35.55+i*1.0
    box('TABLERO_METALICO', XEi-.75, XEi-.01, F, F+2.0, a+.01, a+.99); COLS.append([XEi-.75, XEi, a, a+1])
    box('NEGRO_MATE', XEi-.77, XEi-.75, F+1.0, F+1.12, a+.85, a+.88)

# ======================= LUCES =======================
TUB = []
def led(x, y, z, eje, L=1.2, techo=C):
    if eje == 'z':
        box('ACERO_PINTADO_BLANCO', x-.04, x+.04, y+.03, y+.07, z-L/2, z+L/2); box('LED_TUBO', x-.018, x+.018, y-.005, y+.03, z-L/2+.03, z+L/2-.03)
        for zz in (z-L/2+.1, z+L/2-.1): box('GALVANIZADO_LISO', x-.004, x+.004, y+.07, techo, zz, zz+.008)
    else:
        box('ACERO_PINTADO_BLANCO', x-L/2, x+L/2, y+.03, y+.07, z-.04, z+.04); box('LED_TUBO', x-L/2+.03, x+L/2-.03, y-.005, y+.03, z-.018, z+.018)
    TUB.append([round(x, 3), round(y, 3), round(z, 3), eje, L])
z = 20.0
while z < 68.5:
    led((XF+XEi)/2+.1, F+2.95, z, 'z', 1.5); z += 3.5
for (x0, x1, z0, z1) in [(XW,XF,18.2,28.2),(XW,XF,28.2,31.2),(XW,XF,31.2,35.2),(XW,XF,35.2,39.2),(XW,XF,39.2,42.2),(XW,XF,42.2,49.2),
                         (XW,XF,49.2,54.2),(XW,XF,54.2,59.2),(-54.8,XF,59.2,64.2),(XW,-54.8,59.2,69.0)]:
    cx = (x0+x1)/2; nz = max(1, round((z1-z0)/3.5))
    for i in range(nz):
        zc = z0+(i+.5)*(z1-z0)/nz
        for k in ([-2.5, 0, 2.5] if x1-x0 > 8 else [0]):
            led(cx+k, F+HR-.1, zc, 'x', 1.2)
for k in (-1.5, 1.5):
    led(-51.8+k, F+2.95, 66.6, 'x', 1.2)                                # descanso (bajo la losa)

# ======================= ESCALERA (pegada a la oficina Gamma; descanso en la esquina; llega al descanso del 2º nivel) =======================
# medidas realistas: 20 contrahuellas de 0,17 m, huella 0,28 m (SUPUESTO ±2 peldaños)
RZ, HU = .17, .28
LZ0, LZ1 = 72.25, 73.27          # tramo inferior (ancho 1,02), contra el muro norte de la oficina Gamma (z 73,28)
XL0 = -51.1 - 9*HU               # pie del tramo inferior (-53,62)
UX0, UX1 = -51.1, -50.0          # tramo superior y descanso (ancho 1,1)
DZ0 = 72.2                       # borde norte del descanso
def peldano(x0, x1, z0, z1, top, nariz):
    box('MURO_PINTURA_BLANCA', x0, x1, top-RZ if top > RZ else 0, top-.01, z0, z1)
    box('GOMA_NEGRA', x0, x1, top-.01, top, z0, z1)
    if nariz == 'x': box('NARIZ_PELDANO', x0, x0+.04, top-.012, top+.002, z0, z1)
    else:            box('NARIZ_PELDANO', x0, x1, top-.012, top+.002, z1-.04, z1)
# tramo inferior: sube hacia +x
for i in range(1, 10):
    x0 = XL0+HU*(i-1)
    peldano(x0, x0+HU, LZ0, LZ1, RZ*i, 'x')
    box('MURO_PINTURA_BLANCA', x0, x0+HU, 0, RZ*(i-1), LZ0, LZ1)       # macizo bajo el peldaño
# descanso (y 1,7)
box('MURO_PINTURA_BLANCA', UX0, UX1, 0, 1.69, DZ0, LZ1)
box('GOMA_NEGRA', UX0, UX1, 1.69, 1.70, DZ0, LZ1)
box('NARIZ_PELDANO', UX0, UX0+.04, 1.688, 1.702, LZ0, LZ1)
# tramo superior: sube hacia -z (norte) hasta el borde de la losa (z 69)
for j in range(1, 10):
    z1 = DZ0-HU*(j-1); z0 = z1-HU
    peldano(UX0, UX1, z0, z1, 1.7+RZ*j, 'z')
ZT = DZ0-9*HU                    # 69,68: última contrahuella → piso del 2º nivel
box('MURO_PINTURA_BLANCA', UX0, UX1, F-.2, F-.01, 69.0, ZT)            # llegada (prolonga la losa)
box('PISO_N2_PORCELANATO_DAMERO', UX0, UX1, F-.01, F+.007, 69.0, ZT)
box('NARIZ_PELDANO', UX0, UX1, F-.012, F+.004, ZT-.04, ZT)
# losa inclinada bajo el tramo superior (cara inferior visible desde el cuarto bajo la escalera)
poly8('MURO_PINTURA_BLANCA', [(UX0,1.5,DZ0),(UX1,1.5,DZ0),(UX1,F-.2,ZT),(UX0,F-.2,ZT),
                              (UX0,1.7,DZ0),(UX1,1.7,DZ0),(UX1,F,ZT),(UX0,F,ZT)])
# cuarto bajo la escalera (detrás del ascensor): muro oeste con puerta
box('MURO_PINTURA_BLANCA', UX0-.1, UX0, 0, 1.5, 69.1, DZ0)
box('PUERTA_INTERIOR', UX0-.09, UX0-.01, 0, 1.45, 70.0, 70.85)
# caja de la escalera: muro este (x -50,0) hasta el cielo del 2º nivel
box('MURO_PINTURA_BLANCA', UX1, UX1+.12, 0, C+.25, 69.08, LZ1+.01)
# barandas (tubos blancos)
def baranda(p0, p1, alto=.95, barras=4):
    tube('ACERO_PINTADO_BLANCO', (p0[0], p0[1]+alto, p0[2]), (p1[0], p1[1]+alto, p1[2]), .022)
    for k in range(1, barras+1):
        h = alto*k/(barras+1)
        tube('ACERO_PINTADO_BLANCO', (p0[0], p0[1]+h, p0[2]), (p1[0], p1[1]+h, p1[2]), .012)
    for p in (p0, p1): tube('ACERO_PINTADO_BLANCO', p, (p[0], p[1]+alto, p[2]), .02)
baranda((XL0+.05, RZ, LZ0+.03), (UX0, 1.7, LZ0+.03))                   # tramo inferior, lado abierto
baranda((UX0+.03, 1.7, LZ0), (UX0+.03, 1.7, DZ0+.03))                  # borde del descanso
baranda((UX0+.03, 1.7, DZ0), (UX0+.03, F, ZT))                          # tramo superior, lado abierto
tube('ACERO_PINTADO_BLANCO', (UX1-.05, 1.7+.9, DZ0), (UX1-.05, F+.9, ZT), .02)   # pasamanos contra el muro
# muro norte de la escalera bajo el tramo inferior (cierra el macizo) — nada más: el resto es el muro de Gamma

# ======================= ASCENSOR 8 personas / 630 kg (pozo 1,6 × 2,05; puertas en la cara norte en ambos niveles) =======================
AX0, AX1, AZ0, AZ1 = -53.8, -52.2, 69.10, 71.1
AT = C+.3                        # techo del pozo (bajo la cubierta, que parte en 7,55)
DX0, DX1 = -53.4, -52.6          # vano de puerta 0,8 m
box('MURO_PINTURA_BLANCA', AX0, AX0+.15, 0, AT, AZ0, AZ1)
box('MURO_PINTURA_BLANCA', AX1-.15, AX1, 0, AT, AZ0, AZ1)
box('MURO_PINTURA_BLANCA', AX0, AX1, 0, AT, AZ1-.15, AZ1)
box('MURO_PINTURA_BLANCA', AX0, AX1, AT, AT+.15, AZ0, AZ1)
# v102 (Cristian 2026-12-08): el ascensor queda donde está; el POZO crece hasta la huella de la estructura original
# (zona "ascensor" del plano: x -55,9..-52,03, z 68,19..70,73) para tapar el hueco y la sombra horneada en el piso.
# En planta baja la puerta pasa a la cara norte del pozo (línea original z 68,19); en el 2º nivel sigue en z 69,1 (aprobado).
PX0, PX1, PZ0, PZ1 = -55.9, -52.03, 68.19, AZ1
for base, alto_tramo, zf in ((0.0, F-.02, PZ0), (F, AT-F, AZ0)):
    xa = PX0 if base == 0 else AX0
    xb = PX1 if base == 0 else AX1
    box('MURO_PINTURA_BLANCA', xa, DX0, base, base+alto_tramo, zf, zf+.15)
    box('MURO_PINTURA_BLANCA', DX1, xb, base, base+alto_tramo, zf, zf+.15)
    box('MURO_PINTURA_BLANCA', DX0, DX1, base+2.1, base+alto_tramo, zf, zf+.15)
    box('INOX', DX0, (DX0+DX1)/2-.002, base, base+2.1, zf-.03, zf+.01)
    box('INOX', (DX0+DX1)/2+.002, DX1, base, base+2.1, zf-.03, zf+.01)
    box('ALUMINIO_NATURAL', DX0-.07, DX1+.07, base+2.1, base+2.18, zf-.05, zf)
    for e in (DX0-.07, DX1): box('ALUMINIO_NATURAL', e, e+.07, base, base+2.1, zf-.05, zf)
    box('INOX', DX1+.18, DX1+.3, base+1.0, base+1.25, zf-.03, zf)       # botonera
    box('NEGRO_MATE', DX1+.215, DX1+.265, base+1.05, base+1.2, zf-.035, zf-.03)
# resto del pozo en planta baja (hasta bajo la losa del 2º nivel): cara oeste hacia el pasillo, cara este, cara sur y tapa
box('MURO_PINTURA_BLANCA', PX0, PX0+.15, 0, F-.02, PZ0, AZ0)                     # cara oeste, tramo bajo el 2º nivel
box('MURO_PINTURA_BLANCA', PX0, PX0+.15, 0, AT+.15, AZ0, PZ1)                    # cara oeste hasta el techo del pozo (v103: ya no hay cierre oeste que la tape)
box('MURO_PINTURA_BLANCA', PX1-.15, PX1, 0, F-.02, PZ0, PZ1)                      # cara este (línea original x -52,03)
box('MURO_PINTURA_BLANCA', PX0, AX0, 0, AT, PZ1-.15, PZ1)                         # cara sur, parte oeste (hasta el techo del pozo)
box('MURO_PINTURA_BLANCA', AX1, PX1, 0, F-.02, PZ1-.15, PZ1)                      # cara sur, parte este
box('MURO_PINTURA_BLANCA', PX0, PX1, F-.25, F-.03, PZ0, AZ0+.15)                  # tapa bajo la losa (no asoma al 2º nivel)
box('MURO_PINTURA_BLANCA', PX0, AX0, AT, AT+.15, AZ0, PZ1)                        # techo del tramo oeste
# gráfica PrimesMart (turquesa de la marca) en las caras del pozo que dan al paso, al pasillo y a la trastienda
box('PANEL_GRAFICA_PRIME', PX0+.15, PX1-.15, .1, 3.0, PZ1, PZ1+.012)              # cara sur (paso hacia la escalera)
box('PANEL_GRAFICA_PRIME', PX0-.012, PX0, .1, 3.0, PZ0+.2, PZ1)                  # cara oeste (hacia el pasillo de cámaras)
box('PANEL_GRAFICA_PRIME', PX0+.2, DX0-.12, .1, 2.6, PZ0-.012, PZ0)              # cara norte, junto a la puerta (planta baja)
# (la colisión del pozo en planta baja va en el bloque JS: COLS es solo del 2º nivel)


# ======================= CAJA DE LA ESCALERA Y EL ASCENSOR (zona de la recepción; cierra el volumen nuevo) =======================
# La escalera nueva se mete en la franja x -52,03..-49,88 que hoy no tiene piso ni muros (fuera del límite de la recepción).
CT = C+.25                                                     # tapa de la caja (= cara superior del cielo del 2º nivel)
box('PISO_BALDOSA_GRANITICA', -52.13, UX1+.12, -.02, .005, 69.08, 73.38)        # piso bajo la escalera (mismo de la recepción)
box('MURO_PINTURA_BLANCA', -52.03, UX1+.12, 0, CT, 73.28, 73.40)               # cierre sur (prolonga el muro norte de Gamma)
box('MURO_PINTURA_BLANCA', -55.9, -52.03, 3.0, CT, 73.28, 73.40)               # cierre sur sobre la oficina Gamma
# v103 (Cristian 2026-12-10): sin cierre oeste: la escalera queda abierta hacia el pasillo de cámaras (se quitó también el antepecho de la caseta)
# v103: la tapa de la caja pasa a la VISTA (solo se ve en modo 2º nivel, donde el techo de la trastienda se oculta); desde abajo se ve el techo real con su estructura
# tramo de la viga/muro existente (x -51,94) que cruzaba el 2º nivel y la escalera: se recorta en el sim; aquí su reposición
# bajo el cielo de la trastienda (z 65,32..69,08, y 2,95..3,2) va en el bloque JS con el MISMO material (no aquí).

# ======================= MUROS DE LA CÁSCARA RECONSTRUIDOS (mismo material de la cáscara, solo con aberturas) =======================
# SHELL['este'] = [x0,x1,y0,y1,z0,z1] del muro de ventanas;  SHELL['sur'] = [x0,x1,y0,y1,z0,z1] del muro z≈69
ex = SHELL['este']; su = SHELL['sur']
# --- muro de ventanas: ventanas entre pilares, alféizar F+1,55, dintel F+2,85
SILL, LINT = F+1.55, F+2.85
tramos = []; prev = 21.6
for z in PZ_E[1:]:
    tramos.append((prev, z-.3)); prev = z+.3
tramos.append((prev, 68.9))
VEN = []
for a, b in tramos:
    L = b-a; n = max(1, int((L-.2)//2.6)); w = (L-.2*(n+1))/n
    for i in range(n):
        s0 = a+.2+i*(w+.2); VEN.append((s0, s0+w))
cur = ex[4]
X0, X1 = ex[0], ex[1]
def cas(y0, y1, z0, z1):
    box('CASCARA_MURO', X0, X1, y0, y1, z0, z1)
for s0, s1 in VEN:
    cas(ex[2], ex[3], cur, s0)
    cas(ex[2], SILL, s0, s1); cas(LINT, ex[3], s0, s1)
    cur = s1
cas(ex[2], ex[3], cur, ex[5])
# revestimiento interior del muro de ventanas (blanco con franja PrimesMart bajo el alféizar), solo sobre el piso del 2º nivel
XIN = X0
for s0, s1 in [(ex[4] if ex[4] > 21.5 else 21.5, VEN[0][0])] + [(VEN[i][1], VEN[i+1][0]) for i in range(len(VEN)-1)] + [(VEN[-1][1], 69.0)]:
    box('MURO_FRANJA_PRIME', XIN-.012, XIN, F, F+1.2, s0, s1); box('ZOCALO_METALICO', XIN-.02, XIN, F+1.2, F+1.26, s0, s1)
    box('MURO_PINTURA_BLANCA', XIN-.012, XIN, F+1.26, C, s0, s1)
for s0, s1 in VEN:
    box('MURO_FRANJA_PRIME', XIN-.012, XIN, F, F+1.2, s0, s1); box('ZOCALO_METALICO', XIN-.02, XIN, F+1.2, F+1.26, s0, s1)
    box('MURO_PINTURA_BLANCA', XIN-.012, XIN, F+1.26, SILL, s0, s1); box('MURO_PINTURA_BLANCA', XIN-.012, XIN, LINT, C, s0, s1)
    # ventana corredera de aluminio con vidrio
    xm = (X0+X1)/2
    box('VIDRIO_INTERIOR', xm-.006, xm+.006, SILL+.05, LINT-.05, s0+.05, s1-.05)
    for e in (s0, s1-.05): box('ALUMINIO_NATURAL', X0-.02, X1+.02, SILL, LINT, e, e+.05)
    box('ALUMINIO_NATURAL', X0-.06, X1+.02, SILL, SILL+.05, s0, s1); box('ALUMINIO_NATURAL', X0-.02, X1+.02, LINT-.05, LINT, s0, s1)
    m = (s0+s1)/2; box('ALUMINIO_NATURAL', X0-.02, X1+.02, SILL, LINT, m-.02, m+.02)
    # persiana de tela (lamas verticales, recogidas a 1/3)
    n = int((s1-s0)/3/.09)
    for i in range(n):
        za = s0+.05+i*.09
        box('PERSIANA_TELA', XIN-.10, XIN-.09, SILL+.03, LINT-.02, za, za+.08)
    box('ALUMINIO_NATURAL', XIN-.12, XIN-.07, LINT-.02, LINT+.02, s0, s1)
# --- muro sur (z≈69): dos aberturas mínimas (puerta del ascensor y llegada de la escalera)
Z0, Z1 = su[4], su[5]
OPS = [(DX0-.08, DX1+.08, F, F+2.2), (UX0, UX1, F, F+2.3)]
cur = su[0]
for a, b, y0, y1 in sorted(OPS):
    box('CASCARA_MURO', cur, a, su[2], su[3], Z0, Z1)
    box('CASCARA_MURO', a, b, su[2], y0, Z0, Z1); box('CASCARA_MURO', a, b, y1, su[3], Z0, Z1)
    cur = b
box('CASCARA_MURO', cur, su[1], su[2], su[3], Z0, Z1)
# jambas del vano de la escalera y del ascensor (blanco, espesor del muro)
for a, b, y0, y1 in OPS:
    for e in (a, b-.03): box('MURO_PINTURA_BLANCA', e, e+.03, y0, y1, Z0-.01, Z1+.01)
    box('MURO_PINTURA_BLANCA', a, b, y1-.03, y1, Z0-.01, Z1+.01)
# revestimiento interior del muro sur hacia el descanso / reuniones (solo sobre el piso del 2º nivel; cara z0)
segs = []; cur = XWi
for a, b, y0, y1 in sorted(OPS): segs.append((cur, a)); cur = b
segs.append((cur, XEi))
for a, b in segs:
    if b-a < .02: continue
    box('MURO_FRANJA_PRIME', a, b, F, F+1.2, Z0-.012, Z0); box('ZOCALO_METALICO', a, b, F+1.2, F+1.26, Z0-.02, Z0)
    box('MURO_PINTURA_BLANCA', a, b, F+1.26, C, Z0-.012, Z0)
for a, b, y0, y1 in OPS:
    box('MURO_PINTURA_BLANCA', a, b, y1, C, Z0-.012, Z0)
# gráfica PrimesMart junto a la puerta del ascensor (cara visible desde el descanso)
# (sin gráfica en el 2º nivel: en la foto del descanso el ascensor no la tiene)

COLS += [[XW, UX0, 68.85, 69.2], [UX1, XE, 68.85, 69.2]]

# ======================= VISTA EXTERIOR POR LAS VENTANAS (solo se muestra con la cámara dentro del 2º nivel) =======================
GEO_INT = GEO
GEO = {k: [[], [], []] for k in PREV}
YR = SILL - .02                                   # techo exterior a la altura del borde inferior de la ventana (Cristian)
box('CUBIERTA_EXISTENTE', XE+.01, XE+16, YR-.05, YR, 18.2, 69.08)
box('CUBIERTA_EXISTENTE', XE+.01, XE+.25, YR, YR+.35, 18.2, 69.08)      # pretil junto al muro
# ductos de ventilación (galvanizado) con soportes
for zc in (30.0, 45.5, 61.0):
    box('GALVANIZADO_LISO', XE+.6, XE+14, YR+.35, YR+.8, zc-.3, zc+.3)
    for xs in range(1, 14, 2):
        box('GALVANIZADO_LISO', XE+xs, XE+xs+.05, YR, YR+.35, zc-.35, zc+.35)
box('GALVANIZADO_LISO', XE+2.0, XE+2.5, YR+.3, YR+.7, 22.0, 66.0)
for z in range(23, 66, 3): box('GALVANIZADO_LISO', XE+1.95, XE+2.55, YR, YR+.3, z, z+.05)
# equipos de clima sobre el techo
for (x, z) in ((XE+5, 25.0), (XE+5, 38.0), (XE+6, 53.0), (XE+5, 65.0)):
    box('PLASTICO_COLOR_BLANCO', x-.5, x+.5, YR, YR+.9, z-.4, z+.4)
    box('NEGRO_MATE', x-.35, x+.35, YR+.9, YR+.905, z-.3, z+.3)
box('MURO_PINTURA_BLANCA', -55.92, UX1+.12, CT, CT+.12, 69.08, 73.40)          # tapa de la caja de la escalera (v103: solo en modo 2º nivel)
GEO_VISTA = GEO
GEO = GEO_INT

# ======================= CONSTRUIR OBJETOS Y EXPORTAR =======================
def hexrgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
col = bpy.data.collections.get('N2v2') or bpy.data.collections.new('N2v2')
if col.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(col)
tri = 0; NOBEV = ('LED_TUBO', 'VIDRIO_INTERIOR', 'PERSIANA_TELA', 'PISO_N2_PORCELANATO', 'PISO_N2_PORCELANATO_DAMERO', 'HORMIGON_LOSA',
                 'GALVANIZADO_LISO', 'BANDEJA_REJILLA', 'BANDEJA_PERFORADA', 'CASCARA_MURO', 'CUBIERTA_EXISTENTE', 'NEGRO_MATE', 'ACERO_PINTADO_BLANCO', 'PLASTICO_COLOR_ROJO',
                 'ALUMINIO_NATURAL', 'PUERTA_INTERIOR', 'MURO_FRANJA_PRIME', 'ZOCALO_METALICO', 'NARIZ_PELDANO', 'GOMA_NEGRA', 'PISO_BALDOSA_GRANITICA')
for grp, D in (('', GEO_INT), ('vista_', GEO_VISTA)):
  for name, (V, Fc, U) in D.items():
      if not V: continue
      mat = bpy.data.materials.get(name) or bpy.data.materials.new(name); mat.use_nodes = True
      bs = mat.node_tree.nodes.get('Principled BSDF'); bs.inputs['Base Color'].default_value = (*hexrgb(PREV[name]), 1)
      me_ = bpy.data.meshes.new(grp + name); me_.from_pydata(V, [], Fc); me_.update()
      uv = me_.uv_layers.new(name='UVMap')
      for poly, uvs in zip(me_.polygons, U):
          for li, w in zip(poly.loop_indices, uvs): uv.data[li].uv = w
      bm = bmesh.new(); bm.from_mesh(me_); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me_); bm.free()
      me_.materials.append(mat)
      ob = bpy.data.objects.new('n2v2_' + grp + name, me_); col.objects.link(ob)
      if name not in NOBEV:
          bv = ob.modifiers.new('bisel', 'BEVEL'); bv.width = .005; bv.segments = 2; bv.limit_method = 'ANGLE'; bv.harden_normals = True
          ob.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
      tri += sum(len(p.vertices)-2 for p in me_.polygons)
bpy.ops.object.select_all(action='DESELECT')
for ob in col.objects: ob.select_set(True)
path = os.path.join(OUT, 'n2_v2.glb')
bpy.ops.export_scene.gltf(filepath=path, use_selection=True, export_apply=True, export_yup=True, export_materials='EXPORT')
json.dump({'tubos': TUB, 'pilares': PIL, 'F': F, 'C': C, 'HR': HR, 'cols': [[round(v, 3) for v in r] for r in COLS], 'ventanas': VEN}, open(os.path.join(OUT, 'n2_v2_datos.json'), 'w'))
result = {'objs': len(col.objects), 'tri_sin_bisel': tri, 'glb': path, 'kb': os.path.getsize(path)//1024, 'tubos': len(TUB)}
