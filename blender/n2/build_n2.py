# Construye el interior del 2º nivel (fase 1) en coordenadas del simulador.
# Sim: x→Riquelme, y arriba, z→O'Higgins. Blender: X=x, Y=-z, Z=y.
import bpy, bmesh, math, os
F = 3.4      # piso 2º nivel
H = 3.0      # alto tabiques
C = 7.2      # cielo oscuro (SUPUESTO: losa a la vista 3,8 m sobre el piso)
OUT = r"C:\Users\eliza\Desktop\Cowork\Proyect 3D\n2"
os.makedirs(OUT, exist_ok=True)

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
for m in list(bpy.data.materials): bpy.data.materials.remove(m)

MATS = {  # nombre: (rgb, rough, metal, emis)
 'n2_piso_ceramica': ((.78,.78,.76),.35,0,0), 'n2_piso_damero': ((.72,.70,.66),.35,0,0),
 'n2_muro_blanco': ((.86,.86,.84),.85,0,0), 'n2_muro_azul': ((.03,.16,.55),.6,0,0),
 'n2_guardapolvo': ((.55,.56,.58),.45,1,0), 'n2_marco_alu': ((.75,.76,.78),.4,1,0),
 'n2_vidrio': ((.55,.62,.66),.05,0,0), 'n2_puerta': ((.80,.80,.78),.55,0,0),
 'n2_puerta_celosia': ((.82,.82,.80),.6,0,0), 'n2_puerta_franjas': ((.95,.75,.05),.6,0,0),
 'n2_panel_frigo': ((.90,.90,.89),.45,0,0), 'n2_losa_oscura': ((.10,.10,.11),.9,0,0),
 'n2_bandeja_perf': ((.62,.63,.64),.45,1,0), 'n2_bandeja_rejilla': ((.85,.85,.85),.5,0,0),
 'n2_varilla': ((.5,.5,.5),.5,1,0), 'n2_led_carcasa': ((.9,.9,.9),.5,0,0),
 'n2_led': ((1,1,1),.5,0,6.0), 'n2_escalon': ((.04,.04,.04),.85,0,0),
 'n2_nariz': ((.95,.75,.05),.6,0,0), 'n2_hormigon': ((.55,.55,.53),.9,0,0),
 'n2_baranda': ((.88,.88,.86),.4,0,0), 'n2_ascensor_puerta': ((.72,.68,.58),.35,1,0),
 'n2_panel_azul': ((.05,.28,.72),.55,0,0), 'n2_gabinete': ((.62,.63,.64),.5,0,0),
 'n2_persiana': ((.92,.92,.90),.8,0,0),
}
GEO = {k: [[], [], []] for k in MATS}  # verts, faces, uvs

def _uv(p, n):
    ax = max(range(3), key=lambda i: abs(n[i]))
    if ax == 0: return (p[2], p[1])      # cara ±x: (z, y)
    if ax == 2: return (p[0], p[1])      # cara ±z: (x, y)
    return (p[0], p[2])                  # cara ±y: (x, z)

def poly8(mat, P):
    """P: 8 puntos sim (x,y,z) en orden de caja: 0-3 abajo, 4-7 arriba."""
    V, Fc, U = GEO[mat]
    b = len(V)
    for p in P: V.append((p[0], -p[2], p[1]))
    quads = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    for q in quads:
        Fc.append(tuple(b+i for i in q))
        a, c, d = [P[q[0]], P[q[1]], P[q[2]]]
        u = [c[i]-a[i] for i in range(3)]; v = [d[i]-a[i] for i in range(3)]
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        U.append([_uv(P[i], n) for i in q])

def box(mat, x0, x1, y0, y1, z0, z1):
    if x1 - x0 < 1e-4 or y1 - y0 < 1e-4 or z1 - z0 < 1e-4: return
    poly8(mat, [(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)])

def tube(mat, p0, p1, r):
    """Prisma cuadrado entre p0 y p1 (sim)."""
    import mathutils as mu
    a = mu.Vector(p0); b = mu.Vector(p1); d = (b - a).normalized()
    up = mu.Vector((0,1,0)) if abs(d.y) < .9 else mu.Vector((1,0,0))
    s = d.cross(up).normalized() * r; t = d.cross(s).normalized() * r
    c = [(-1,-1),(1,-1),(1,1),(-1,1)]
    P = [tuple(a + s*i + t*j) for i, j in c] + [tuple(b + s*i + t*j) for i, j in c]
    poly8(mat, P)

def banded(x0, x1, ya, yb, z0, z1, base=F, top=H, frigo=False):
    """Tramo de muro con franja azul (0–1,2), guardapolvo y blanco; alturas relativas a base."""
    if frigo:
        box('n2_panel_frigo', x0, x1, base+ya, base+min(yb, top), z0, z1)
        if yb > top: box('n2_muro_blanco', x0, x1, base+top, base+yb, z0, z1)
        return
    cuts = [(0, 1.2, 'n2_muro_azul'), (1.2, 1.26, 'n2_guardapolvo'), (1.26, 99, 'n2_muro_blanco')]
    for c0, c1, m in cuts:
        a, b = max(ya, c0), min(yb, c1)
        if b - a > 1e-4:
            if m == 'n2_guardapolvo':
                ex = .012
                if x1 - x0 < z1 - z0: box(m, x0-ex, x1+ex, base+a, base+b, z0, z1)
                else: box(m, x0, x1, base+a, base+b, z0-ex, z1+ex)
            else:
                box(m, x0, x1, base+a, base+b, z0, z1)

def wall(axis, c, t, s0, s1, ops, base=F, top=H, frigo=False, h_tot=None):
    """Muro a lo largo de 'z' (x fijo=c) o 'x' (z fijo=c). ops: (a, b, ya, yb, tipo)."""
    hh = h_tot if h_tot else top
    def seg(a, b, ya, yb):
        if axis == 'z': banded(c-t/2, c+t/2, ya, yb, a, b, base, top, frigo)
        else:          banded(a, b, ya, yb, c-t/2, c+t/2, base, top, frigo)
    cur = s0
    for a, b, ya, yb, k in sorted(ops):
        seg(cur, a, 0, hh)
        if ya > 0: seg(a, b, 0, ya)
        if yb < hh: seg(a, b, yb, hh)
        fill(axis, c, t, a, b, ya, yb, k, base)
        cur = b
    seg(cur, s1, 0, hh)

def fill(axis, c, t, a, b, ya, yb, k, base):
    def B(m, a_, b_, y0, y1, th):
        if axis == 'z': box(m, c-th/2, c+th/2, base+y0, base+y1, a_, b_)
        else:           box(m, a_, b_, base+y0, base+y1, c-th/2, c+th/2)
    fw = .05
    if k in ('puerta', 'celosia', 'franjas', 'vidrio_puerta'):
        m = {'puerta': 'n2_puerta', 'celosia': 'n2_puerta_celosia', 'franjas': 'n2_puerta_franjas', 'vidrio_puerta': 'n2_vidrio'}[k]
        B(m, a+fw, b-fw, ya, yb-fw, .04)
        B('n2_marco_alu', a, a+fw, ya, yb, t+.02); B('n2_marco_alu', b-fw, b, ya, yb, t+.02); B('n2_marco_alu', a, b, yb-fw, yb, t+.02)
        if k != 'vidrio_puerta':  # manilla
            hx = b - fw - .12
            B('n2_guardapolvo', hx-.06, hx+.06, ya+1.0, ya+1.04, .1)
    elif k == 'ventana':
        B('n2_vidrio', a+fw, b-fw, ya+fw, yb-fw, .012)
        for e in (a, b-fw): B('n2_marco_alu', e, e+fw, ya, yb, t+.02)
        B('n2_marco_alu', a, b, ya, ya+fw, t+.06); B('n2_marco_alu', a, b, yb-fw, yb, t+.02)
        mid = (a + b) / 2; B('n2_marco_alu', mid-.02, mid+.02, ya, yb, t+.03)  # corredera
    elif k == 'vano':
        B('n2_marco_alu', a, a+fw, ya, yb, t+.02); B('n2_marco_alu', b-fw, b, ya, yb, t+.02); B('n2_marco_alu', a, b, yb-fw, yb, t+.02)

# ---------- piso
box('n2_piso_ceramica', -59.2, -46.4, F-.02, F+.005, 18.2, 64.2)
box('n2_piso_ceramica', -59.2, -54.8, F-.02, F+.005, 64.2, 69.0)
box('n2_piso_ceramica', -48.8, -46.4, F-.02, F+.005, 64.2, 69.0)
box('n2_piso_damero',   -54.8, -48.8, F-.02, F+.006, 64.2, 69.0)

# ---------- frente de salas hacia el pasillo (x = -48.8)
XF, T = -48.8, .1
# casino: muro de vidrio z 21.5–28.2
for i in range(6):
    a = 21.5 + i * (28.2-21.5)/6; b = a + (28.2-21.5)/6
    if i == 5:
        fill('z', XF, T, a, b, 0, 2.4, 'vidrio_puerta', F)
    else:
        box('n2_vidrio', XF-.006, XF+.006, F+.05, F+2.4, a+.03, b-.03)
        box('n2_marco_alu', XF-.03, XF+.03, F, F+2.4, a, a+.04)
    box('n2_marco_alu', XF-.03, XF+.03, F+2.36, F+2.42, a, b)
    box('n2_marco_alu', XF-.03, XF+.03, F, F+.05, a, b)
box('n2_marco_alu', XF-.03, XF+.03, F, F+2.4, 28.16, 28.2)
banded(XF-T/2, XF+T/2, 2.42, H, 21.5, 28.2)
# frigorífico (panel blanco, puerta corredera)
wall('z', XF, T, 28.2, 31.2, [(29.1, 30.4, 0, 2.2, 'puerta')], frigo=True)
# resto del frente
wall('z', XF, T, 31.2, 64.2, [
    (32.0, 32.9, 0, 2.1, 'celosia'), (36.0, 36.9, 0, 2.1, 'celosia'),       # baños
    (40.1, 41.3, 0, 2.1, 'vano'),                                           # termos
    (44.9, 46.5, 0, 2.2, 'vano'),                                           # casilleros
    (49.6, 50.5, 0, 2.1, 'puerta'), (51.0, 53.6, 1.0, 2.2, 'ventana'),      # oficina 1
    (54.6, 55.5, 0, 2.1, 'puerta'), (56.0, 58.6, 1.0, 2.2, 'ventana'),      # oficina 2
    (59.6, 60.5, 0, 2.1, 'puerta'), (61.0, 63.6, 1.0, 2.2, 'ventana')])     # oficina 3

# ---------- tabiques entre salas (eje x)
for z in (28.2, 31.2, 35.2, 39.2, 42.2, 49.2, 54.2, 59.2):
    wall('x', z, T, -59.2, -48.8, [])
wall('x', 64.2, T, -54.8, -48.8, [])
wall('z', -54.8, T, 59.2, 69.0, [(65.0, 65.9, 0, 2.1, 'puerta')])          # sala de reuniones
# sala eléctrica (fin del pasillo)
wall('x', 21.5, T, -48.8, -46.4, [(-48.1, -47.2, 0, 2.1, 'franjas')])
wall('z', XF, T, 18.2, 21.5, [])

# ---------- muro de ventanas (interior del muro este, x ≈ -46.5)
XE = -46.5
ops = []
z = 22.0
while z + 2.6 <= 68.6:
    ops.append((z, z + 2.6, 1.55, 2.85, 'ventana')); z += 3.0
wall('z', XE, .08, 21.5, 69.0, ops, h_tot=C-F)
for a, b, ya, yb, k in ops:   # persianas verticales (lamas)
    n = int((b-a)/.09)
    for i in range(n):
        za = a + .05 + i*.09
        box('n2_persiana', XE-.09, XE-.08, F+ya+.03, F+yb-.06, za, za+.08)

# ---------- tableros eléctricos (gabinetes grises en el pasillo)
for i in range(3):
    a = 35.55 + i*1.0
    box('n2_gabinete', -47.35, -46.6, F, F+2.0, a+.01, a+.99)
    box('n2_guardapolvo', -47.37, -47.35, F+1.0, F+1.12, a+.85, a+.88)

# ---------- cielo oscuro y bandejas
box('n2_losa_oscura', -59.2, -46.4, C, C+.15, 18.2, 69.0)
def bandeja(x0, x1, y, mat):
    box(mat, x0, x1, y, y+.012, 21.6, 68.8)
    box(mat, x0, x0+.012, y, y+.08, 21.6, 68.8); box(mat, x1-.012, x1, y, y+.08, 21.6, 68.8)
    z = 22.0
    while z < 68.8:
        box('n2_varilla', x0-.05, x1+.05, y-.04, y, z, z+.04)               # travesaño
        for xx in (x0-.04, x1+.03): box('n2_varilla', xx, xx+.01, y-.04, C, z+.015, z+.025)
        z += 1.5
bandeja(-48.72, -48.32, F+3.30, 'n2_bandeja_perf')
bandeja(-47.45, -46.85, F+3.22, 'n2_bandeja_rejilla')
for x in (-47.33, -47.21, -47.09, -46.97):  # malla: alambres longitudinales
    box('n2_bandeja_rejilla', x, x+.006, F+3.22, F+3.30, 21.6, 68.8)

# ---------- tubos LED
TUB = []
def led(x, y, z, eje, L=1.5):
    if eje == 'z':
        box('n2_led_carcasa', x-.04, x+.04, y+.03, y+.07, z-L/2, z+L/2); box('n2_led', x-.018, x+.018, y-.005, y+.03, z-L/2+.03, z+L/2-.03)
        for zz in (z-L/2+.1, z+L/2-.1): box('n2_varilla', x-.004, x+.004, y+.07, F+3.22, zz, zz+.008)
    else:
        box('n2_led_carcasa', x-L/2, x+L/2, y+.03, y+.07, z-.04, z+.04); box('n2_led', x-L/2+.03, x+L/2-.03, y-.005, y+.03, z-.018, z+.018)
        for xx in (x-L/2+.1, x+L/2-.1): box('n2_varilla', xx, xx+.008, y+.07, C, z-.004, z+.004)
    TUB.append([round(x,3), round(y,3), round(z,3), eje, L])
z = 23.5
while z < 68:
    led(-47.15, F+3.0, z, 'z'); z += 4.0
for (x0, x1, z0, z1) in [(-59.2,-48.8,18.2,28.2),(-59.2,-48.8,28.2,31.2),(-59.2,-48.8,31.2,35.2),(-59.2,-48.8,35.2,39.2),
                         (-59.2,-48.8,39.2,42.2),(-59.2,-48.8,42.2,49.2),(-59.2,-48.8,49.2,54.2),(-59.2,-48.8,54.2,59.2),
                         (-54.8,-48.8,59.2,64.2),(-59.2,-54.8,59.2,69.0),(-54.8,-48.8,64.2,69.0)]:
    cx = (x0 + x1) / 2; nz = max(1, round((z1 - z0) / 3.5))
    for i in range(nz):
        zc = z0 + (i + .5) * (z1 - z0) / nz
        for k in ([-2.5, 0, 2.5] if x1 - x0 > 8 else [0]):
            led(cx + k, F+2.75, zc, 'x', 1.2)

# ---------- muro sur (z = 69) que reemplaza el de la cáscara, con aberturas
ZS = 69.0
wall('x', ZS + .065, .13, -59.2, -46.4, [(-53.45, -52.65, 0, 2.1, 'vano'), (-52.2, -50.03, 0, 2.8, 'vano')], base=F, h_tot=10.3-F)
box('n2_muro_blanco', -59.2, -46.4, 3.0, F, ZS, ZS+.13)

# ---------- pozo del ascensor (x -53.9..-52.2, z 69..71.54)
AX0, AX1, AZ0, AZ1 = -53.9, -52.2, 69.13, 71.54
box('n2_muro_blanco', AX0, AX0+.15, 0, C, AZ0, AZ1)
box('n2_muro_blanco', AX1-.15, AX1, 0, C, AZ0, AZ1)
box('n2_muro_blanco', AX0, AX1, 0, C, AZ1-.15, AZ1)
for base in (0.0, F):  # cara norte con puerta en cada nivel
    box('n2_muro_blanco', AX0, -53.45, base, base+2.2, AZ0, AZ0+.15)
    box('n2_muro_blanco', -52.65, AX1, base, base+2.2, AZ0, AZ0+.15)
    box('n2_muro_blanco', AX0, AX1, base+2.2, base+(F if base == 0 else C-F), AZ0, AZ0+.15)
    box('n2_ascensor_puerta', -53.45, -53.052, base, base+2.1, AZ0+.02, AZ0+.06)
    box('n2_ascensor_puerta', -53.048, -52.65, base, base+2.1, AZ0+.02, AZ0+.06)
    box('n2_marco_alu', -53.52, -52.58, base+2.1, base+2.2, AZ0-.01, AZ0+.03)
    for e in (-53.52, -52.65): box('n2_marco_alu', e, e+.07, base, base+2.1, AZ0-.01, AZ0+.03)
    box('n2_guardapolvo', -52.5, -52.38, base+1.0, base+1.2, AZ0-.02, AZ0)   # botonera
# envoltura azul en planta baja (genérica, sin marca)
box('n2_panel_azul', AX0-.01, AX0, .3, 3.0, AZ0+.1, AZ1)
box('n2_panel_azul', AX0, AX1, .3, 3.0, AZ1, AZ1+.01)

# ---------- escalera en U (x -52.2..-50.03, z 69..73.28)
LZ0, LZ1 = 71.9, 73.28
box('n2_hormigon', -52.2, -50.03, 1.5, 1.7, LZ0, LZ1)            # descanso
box('n2_escalon', -52.2, -50.03, 1.7, 1.71, LZ0, LZ1)
# tramo A (sube hacia el sur): x -51.03..-50.03, 9 escalones + descanso
for i in range(1, 10):
    za, zb = LZ0 - .24*(10-i), LZ0 - .24*(9-i); top = .17*i
    box('n2_escalon', -51.03, -50.03, 0, top, za, zb)
    box('n2_nariz', -51.03, -50.03, top-.005, top+.004, za, za+.04)
# tramo B (sube hacia el norte): x -52.2..-51.2, del descanso al 2º nivel
for j in range(1, 10):
    za, zb = LZ0 - .29*j, LZ0 - .29*(j-1); top = 1.7 + .17*j
    box('n2_escalon', -52.2, -51.2, top-.17, top, za, zb)
    box('n2_nariz', -52.2, -51.2, top-.005, top+.004, zb-.04, zb)
poly8('n2_hormigon', [(-52.2,1.5,LZ0),(-51.2,1.5,LZ0),(-51.2,3.2,69.29),(-52.2,3.2,69.29),
                      (-52.2,1.7,LZ0),(-51.2,1.7,LZ0),(-51.2,3.4,69.29),(-52.2,3.4,69.29)])
box('n2_piso_ceramica', -52.2, -50.03, F-.2, F+.005, ZS, 69.29)      # llegada
box('n2_muro_blanco', -50.13, -50.03, 0, C, ZS, LZ1)                 # muro este de la caja
# barandas (tubos blancos horizontales + pasamanos)
def baranda(p0, p1, alto=.95, barras=4):
    tube('n2_baranda', (p0[0], p0[1]+alto, p0[2]), (p1[0], p1[1]+alto, p1[2]), .022)
    for k in range(1, barras+1):
        h = alto * k / (barras + 1)
        tube('n2_baranda', (p0[0], p0[1]+h, p0[2]), (p1[0], p1[1]+h, p1[2]), .012)
    for p in (p0, p1): tube('n2_baranda', p, (p[0], p[1]+alto, p[2]), .02)
baranda((-51.06, .17, LZ0-.24*9), (-51.06, 1.7, LZ0))               # tramo A, lado interior
baranda((-51.17, 1.7, LZ0), (-51.17, 3.4, 69.29))                    # tramo B, lado interior
baranda((-52.17, 1.7, AZ1+.02), (-52.17, 1.7, LZ1-.02))              # descanso, lado oeste
baranda((-51.2, F, ZS+.15), (-50.06, F, ZS+.15))                     # borde del 2º nivel sobre el tramo A

# ---------- construir objetos
col = bpy.data.collections.get('N2') or bpy.data.collections.new('N2')
if col.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(col)
tri = 0
for name, (V, Fc, U) in GEO.items():
    if not V: continue
    rgb, ro, me, em = MATS[name]
    mat = bpy.data.materials.new(name); mat.use_nodes = True
    bs = mat.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = (*rgb, 1); bs.inputs['Roughness'].default_value = ro; bs.inputs['Metallic'].default_value = me
    if em: bs.inputs['Emission Color'].default_value = (*rgb, 1); bs.inputs['Emission Strength'].default_value = em
    if name == 'n2_vidrio': bs.inputs['Alpha'].default_value = .35
    me_ = bpy.data.meshes.new(name); me_.from_pydata(V, [], Fc); me_.update()
    uv = me_.uv_layers.new(name='UVMap')
    for poly, uvs in zip(me_.polygons, U):
        for li, w in zip(poly.loop_indices, uvs): uv.data[li].uv = w
    bm = bmesh.new(); bm.from_mesh(me_); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me_); bm.free()
    me_.materials.append(mat)
    ob = bpy.data.objects.new(name, me_); col.objects.link(ob)
    if name not in ('n2_led', 'n2_vidrio', 'n2_persiana', 'n2_piso_ceramica', 'n2_piso_damero', 'n2_losa_oscura', 'n2_varilla', 'n2_bandeja_rejilla'):
        bv = ob.modifiers.new('bisel', 'BEVEL'); bv.width = .006; bv.segments = 2; bv.limit_method = 'ANGLE'; bv.harden_normals = True
        ob.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
    tri += sum(len(p.vertices) - 2 for p in me_.polygons)

bpy.ops.object.select_all(action='DESELECT')
for ob in col.objects: ob.select_set(True)
path = os.path.join(OUT, 'n2_interior_v1.glb')
bpy.ops.export_scene.gltf(filepath=path, use_selection=True, export_apply=True, export_yup=True, export_materials='EXPORT')
import json
json.dump(TUB, open(os.path.join(OUT, 'n2_tubos_v1.json'), 'w'))
result = {'objs': len(col.objects), 'tri_sin_bisel': tri, 'glb': path, 'kb': os.path.getsize(path)//1024, 'tubos': len(TUB)}
